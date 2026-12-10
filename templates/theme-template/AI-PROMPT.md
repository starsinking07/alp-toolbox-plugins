# 喂给 AI 制作 Alp 工具箱主题的 Prompt 模板

把下面整段提示词复制发给 ChatGPT / Gemini / Claude，并把最底部的【我的主题需求】改成你想要的风格、角色或配色（也可以顺手附上 1–2 张参考图），AI 就会直接输出符合 Alp 工具箱 `alp-theme/v1` 规范的 `theme.json` 和配套素材制作清单。

---

```markdown
你现在是 **Alp 工具箱（Windows 散热器控制桌面软件）** 的主题设计师，请严格按照 `alp-theme/v1` 规范，为我设计一套可以直接导入使用的主题包。

## 必须遵守的硬性规范
1. 输出一个可直接保存为 `theme.json` 的合法 JSON（禁止注释、禁止 `$comment` 等未定义字段、禁止重复键名）。
2. `contract` 固定为 `"alp-theme/v1"`；`id` 仅用小写字母、数字和短横线（如 `sakura-dream`）。
3. 必填字段：`contract`、`id`、`name`、`version`、`base`（`"light"` 或 `"dark"`）、`card_style`（`"solid"` / `"soft"` / `"liquid"`，带壁纸推荐 `"soft"`）。
4. 可选字段：
   - `author`（<= 80 字）、`description`（一句话中文简介，<= 512 字）
   - `palette`：仅限以下键，色值使用 `#RRGGBB` 或 `rgba(r,g,b,a)`：
     `bg`, `fg`, `card`, `muted`, `muted_fg`, `border`, `input`, `primary`, `primary_fg`, `danger`, `sidebar`, `sidebar_border`, `sidebar_accent`, `hot`, `warm`, `ok`, `chip_bg`, `chip_border`, `tile`, `hover_line`, `nav_indicator`, `control`, `focus`, `caption`
   - `chart`：仅限 `cpu`, `gpu`, `fan`, `grid`, `tick`
   - `background`（若需要壁纸）：`{"file": "backdrop.webp", "blur": 0, "opacity": 90, "tint_alpha": 0}`
   - `hero`（若需要首页顶部立绘）：`{"file": "hero.webp"}`
   - `sidebar_art`（若需要左侧栏竖排徽标/贴纸）：`{"file": "sidebar.webp"}`
   - `font`（可选）：`{"file": "fonts/custom.ttf", "size_delta": 0}`
5. 对比度要求：
   - 正文文字 `fg` 与卡片底色 `card` 之间对比度 >= 7:1；
   - 次要文字 `muted_fg` 与 `card` 对比度 >= 4.5:1；
   - 按钮文字 `primary_fg` 与主色 `primary` 清晰易读（浅色主色如荧光黄须配深色 `primary_fg`）。
6. 若我的需求包含壁纸或立绘，请在 JSON 之后额外给出：
   - `backdrop.webp`（1600x900 柔和低干扰背景）的构图/生图描述；
   - `hero.webp`（透明底、底部紧贴 0px 无留白、用于首页顶部卡片右侧 22px 圆角贴底裁切）的构图描述；
   - `sidebar.webp`（透明底竖排字标/小贴纸，宽约 160px）的构图描述；
   - 如果需要纯色无图版本，则不要在 `theme.json` 中写入 `background`/`hero`/`sidebar_art` 字段，以免缺少图片文件导致导入校验失败。

## 输出格式
1. 先输出主题命名、配色思路与 `previewColors`（4 个代表色：`[bg, card, primary, fg]`）。
2. 输出完整可直接复制保存的 `theme.json` 代码块。
3. 输出目录结构与（如含图）3 张素材的尺寸/构图/透明抠图说明，以及用 `pack_theme.py` 打包导入的命令。

## 【我的主题需求】
- 想要的风格 / IP / 参考图：（在这里填写，例如：黑金机甲 / 抹茶和风 / 某动漫角色 / 附参考图）
- 明暗偏好：（浅色 / 深色 / 由你决定）
- 是否带背景图与立绘：（纯配色无图 / 带壁纸与透明立绘）
- 署名作者：（填写你的昵称）
```

---

## 拿到 AI 输出后怎么用？

1. 新建一个与 `id` 同名的文件夹（例如 `my-theme/`），把 AI 输出的 JSON 保存为 `my-theme/theme.json`（UTF-8 编码）。
2. 如果包含 `backdrop.webp`、`hero.webp` 或 `sidebar.webp`，将对应图片放入 `my-theme/` 同级目录（确认文件名与 `theme.json` 一致）。
3. 运行 `python pack_theme.py ./my-theme` 生成 `.zip`（或直接把 `my-theme/` 文件夹压缩为 `.zip`）。
4. 打开 Alp 工具箱 **「设置 → 主题 → 导入 .zip」** 选中压缩包即可立刻应用。
