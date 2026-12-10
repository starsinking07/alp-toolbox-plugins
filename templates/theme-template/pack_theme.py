"""Validate and package an Alp Toolbox theme folder into a ready-to-import .zip archive."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile

CONTRACT = 'alp-theme/v1'
ID_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{0,63}$')
VERSION_RE = re.compile(r'^[0-9A-Za-z._-]{1,48}$')
COLOR_RE = re.compile(r'^(?:#[0-9a-fA-F]{6}|rgba?\(\s*\d{1,3}\s*,\s*\d{1,3}\s*,\s*\d{1,3}(?:\s*,\s*(?:0|1|0?\.\d+|\d{1,3}%?))?\s*\))$')
TOP_KEYS = {
    'contract', 'id', 'name', 'version', 'base', 'card_style', 'author', 'description',
    'palette', 'chart', 'background', 'hero', 'sidebar_art', 'font',
}
PALETTE_KEYS = {
    'bg', 'fg', 'card', 'muted', 'muted_fg', 'border', 'input', 'primary', 'primary_fg',
    'danger', 'sidebar', 'sidebar_border', 'sidebar_accent', 'hot', 'warm', 'ok',
    'chip_bg', 'chip_border', 'tile', 'hover_line', 'nav_indicator', 'control', 'focus', 'caption',
}
CHART_KEYS = {'cpu', 'gpu', 'fan', 'grid', 'tick'}
MAX_ZIP_BYTES = 15 * 1024 * 1024
MAX_FILES = 32


def _check_rel_file(folder: Path, rel: object, label: str) -> Path:
    if not isinstance(rel, str) or not rel or rel.startswith('/') or '\\' in rel or ':' in rel:
        raise ValueError(f'{label}: must be a clean relative POSIX path')
    parts = Path(rel).parts
    if any(part in ('', '.', '..') for part in parts):
        raise ValueError(f'{label}: path traversal is forbidden ({rel!r})')
    target = (folder / rel).resolve()
    if not target.is_relative_to(folder.resolve()) or not target.is_file():
        raise ValueError(f'{label}: referenced file not found ({rel!r})')
    return target


def validate_folder(folder: Path) -> tuple[dict, list[tuple[str, Path]]]:
    manifest_path = folder / 'theme.json'
    if not manifest_path.is_file():
        raise ValueError('theme.json not found in target folder')
    raw = manifest_path.read_text(encoding='utf-8')
    if len(raw.encode('utf-8')) > 65536:
        raise ValueError('theme.json exceeds 64 KiB limit')

    def _no_dups(pairs):
        out = {}
        for key, value in pairs:
            if key in out:
                raise ValueError(f'Duplicate JSON key: {key!r}')
            out[key] = value
        return out

    data = json.loads(raw, object_pairs_hook=_no_dups)
    if not isinstance(data, dict):
        raise ValueError('theme.json root must be a JSON object')
    extra = set(data) - TOP_KEYS
    if extra:
        raise ValueError(f'Unsupported top-level keys: {sorted(extra)}')
    if data.get('contract') != CONTRACT:
        raise ValueError(f'contract must be {CONTRACT!r}')
    tid = data.get('id', '')
    if not isinstance(tid, str) or not ID_RE.fullmatch(tid):
        raise ValueError(f'Invalid theme id: {tid!r}')
    name = data.get('name', '')
    if not isinstance(name, str) or not name.strip() or len(name) > 80:
        raise ValueError('name must be a non-empty string (<= 80 chars)')
    version = data.get('version', '')
    if not isinstance(version, str) or not VERSION_RE.fullmatch(version):
        raise ValueError(f'Invalid version: {version!r}')
    if data.get('base') not in ('light', 'dark'):
        raise ValueError('base must be "light" or "dark"')
    if data.get('card_style') not in ('solid', 'soft', 'liquid'):
        raise ValueError('card_style must be "solid", "soft", or "liquid"')

    for section, allowed in (('palette', PALETTE_KEYS), ('chart', CHART_KEYS)):
        mapping = data.get(section)
        if mapping is None:
            continue
        if not isinstance(mapping, dict):
            raise ValueError(f'{section} must be an object')
        bad_keys = set(mapping) - allowed
        if bad_keys:
            raise ValueError(f'{section}: unsupported keys {sorted(bad_keys)}')
        for key, color in mapping.items():
            if not isinstance(color, str) or not COLOR_RE.fullmatch(color.strip()):
                raise ValueError(f'{section}.{key}: invalid color {color!r}')

    files: list[tuple[str, Path]] = [('theme.json', manifest_path)]
    seen = {'theme.json'}
    for slot in ('background', 'hero', 'sidebar_art', 'font'):
        block = data.get(slot)
        if block is None:
            continue
        if not isinstance(block, dict):
            raise ValueError(f'{slot} must be an object')
        rel = block.get('file')
        target = _check_rel_file(folder, rel, f'{slot}.file')
        norm = Path(rel).as_posix()
        if norm not in seen:
            files.append((norm, target))
            seen.add(norm)

    if len(files) > MAX_FILES:
        raise ValueError(f'Too many files ({len(files)} > {MAX_FILES})')
    total_raw = sum(path.stat().st_size for _, path in files)
    if total_raw > MAX_ZIP_BYTES:
        raise ValueError(f'Uncompressed size exceeds 15 MiB ({total_raw} bytes)')
    return data, files


def build_zip(folder: Path, output: Path | None = None) -> Path:
    data, files = validate_folder(folder)
    tid = data['id']
    version = data['version']
    dest = output or (folder.parent / f'{tid}-v{version}.zip')
    with zipfile.ZipFile(dest, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel, src in files:
            arcname = f'{tid}/{rel}'
            zf.write(src, arcname)
    raw = dest.read_bytes()
    if len(raw) > MAX_ZIP_BYTES:
        dest.unlink(missing_ok=True)
        raise ValueError(f'Compressed archive exceeds 15 MiB ({len(raw)} bytes)')
    sha = hashlib.sha256(raw).hexdigest()
    palette = data.get('palette') or {}
    default_preview = ['#0f172a', '#1e293b', '#38bdf8', '#f8fafc'] if data['base'] == 'dark' else ['#f8fafc', '#ffffff', '#2563eb', '#0f172a']
    preview = [palette.get(k, d) for k, d in zip(('bg', 'card', 'primary', 'fg'), default_preview)]
    entry = {
        'id': tid,
        'name': data['name'],
        'version': version,
        'base': data['base'],
        'card_style': data['card_style'],
        'author': data.get('author') or 'Community',
        'description': data.get('description') or '',
        'downloadUrl': f'https://github.com/starsinking07/alp-toolbox-plugins/raw/main/themes/{tid}/dist/{dest.name}',
        'size': len(raw),
        'sha256': sha,
        'previewColors': preview,
    }
    print(f'[OK] Packed: {dest.name} ({len(raw)} bytes)')
    print(f'[OK] SHA-256: {sha}')
    print('[INFO] catalog.json entry preview:')
    print(json.dumps(entry, ensure_ascii=False, indent=2))
    return dest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('theme_dir', type=Path, help='Folder containing theme.json and referenced assets')
    parser.add_argument('-o', '--output', type=Path, default=None, help='Optional output .zip path')
    args = parser.parse_args()
    try:
        build_zip(args.theme_dir.resolve(), args.output.resolve() if args.output else None)
    except Exception as exc:
        print(f'[ERROR] {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
