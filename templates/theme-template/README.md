# Alp 工具箱主题制作模板（手工制作 / 喂给 AI 通用）

本目录提供 **Alp 工具箱声明式主题包（`alp-theme/v1`）** 的起步模板、字段速查、AI 提示词与一键打包脚本。无论你是自己手工调色配图，还是把规范喂给 ChatGPT / Gemini / Claude 帮你生成，都可以按下面的步骤在几分钟内做出一个可直接导入 Alp 工具箱的 `.zip` 主题包。

- 想直接让 AI 帮你生成：打开并复制 [AI-PROMPT.md](AI-PROMPT.md) 发给任意大模型即可。
- 最小可运行的清单模板：[theme.json](theme.json)
- 一键校验并打包为 `.zip`：[pack_theme.py](pack_theme.py)

---

## 一、主题包目录结构

### 1. 纯配色主题（最小结构）

```text
my-theme/
└─ theme.json          # 必填（<= 64 KiB）
```

### 2. 带壁纸、Hero 人物立绘、侧栏装饰与字体的完整结构

```text
my-theme/
├─ theme.json          # 必填：主题清单
├─ backdrop.webp       # 可选：主窗口背景幕布（PNG / JPEG / WebP / BMP，建议 1600x900）
├─ hero.webp           # 可选：首页顶部 Hero 卡右侧立绘（建议透明底 PNG / WebP，底部裁齐 0px 贴底）
├─ sidebar.webp        # 可选：左侧导航栏留白区竖版徽标/贴纸（建议透明底 PNG / WebP）
└─ fonts/
   └─ custom.ttf       # 可选：自定义 UI 字体（仅 .ttf / .otf，内存加载不锁文件）
```

> **提示**：当不需要图片或字体时，直接省略对应的 `background` / `hero` / `sidebar_art` / `font` 字段即可；切回「内置默认」或未配置 `hero` 时，首页会自动恢复当前散热器机型产品图。

---

## 二、`theme.json` 完整字段规范

> **严格校验规则**：`theme.json` 不允许出现未定义的额外字段（请勿保留 `$comment` 等注释键）或重复键名；未填写的 `palette` / `chart` 键会按 `base` 与 `primary` 自动派生补齐。

| 字段 | 必填 | 类型 / 约束 | 说明 |
| --- | --- | --- | --- |
| `contract` | 是 | 固定 `"alp-theme/v1"` | 主题协议版本 |
| `id` | 是 | `^[a-z0-9][a-z0-9-]{0,63}$`（工具箱也兼容 `_`） | 唯一 ID，须与目录名一致 |
| `name` | 是 | 1–80 字符 | 界面显示的主题名称 |
| `version` | 是 | 如 `"1.0.0"` | 语义版本号 |
| `base` | 是 | `"light"` \| `"dark"` | 明暗基底 |
| `card_style` | 是 | `"solid"` \| `"soft"` \| `"liquid"` | 卡片材质（带壁纸推荐 `"soft"`） |
| `author` | 否 | <= 80 字符 | 原作者署名 |
| `description` | 否 | <= 512 字符（允许换行） | 一句话风格说明 |
| `palette` | 否 | `#RRGGBB` 或 `rgba(...)` 映射 | 可选键：`bg`、`fg`、`card`、`muted`、`muted_fg`、`border`、`input`、`primary`、`primary_fg`、`danger`、`sidebar`、`sidebar_border`、`sidebar_accent`、`hot`、`warm`、`ok`、`chip_bg`、`chip_border`、`tile`、`hover_line`、`nav_indicator`、`control`、`focus`、`caption` |
| `chart` | 否 | `#RRGGBB` 或 `rgba(...)` 映射 | 可选键：`cpu`、`gpu`、`fan`、`grid`、`tick` |
| `background` | 否 | 对象 | `{"file": "backdrop.webp", "blur": 0, "opacity": 90, "tint_alpha": 0}`（`blur`: `0..24`，`opacity`: `0..100`，`tint_alpha`: `0..255`） |
| `hero` | 否 | 对象 | `{"file": "hero.webp"}`（状态页顶部 Hero 卡右侧贴底视觉图，需 `v0.2.3-beta-1209 r4+`） |
| `sidebar_art` | 否 | 对象 | `{"file": "sidebar.webp"}`（左侧导航栏中下部留白区装饰图，需 `v0.2.3-beta-1209 r4+`） |
| `font` | 否 | 对象 | `{"file": "fonts/custom.ttf", "size_delta": 0}`（`size_delta`: `-2..2`） |

### 视觉素材设计建议

- **`backdrop.webp`**：推荐 `1600×900` 或 `1920×1080` WebP（体积 30–120 KiB），画面尽量留出柔和低噪点区域，搭配 `card_style: "soft"` 与 `opacity: 84..94` 可兼顾通透感与文字清晰度。
- **`hero.webp`**：状态页顶部 Hero 卡会沿 `22 px` 圆角 **0px 贴齐下边框** 绘制。制作透明人物/物体立绘时，务必把底部透明留白裁干净（紧贴底部边缘），避免视觉悬空。
- **`sidebar.webp`**：显示在左侧导航栏下方留白区，推荐竖排标题字标或小徽章（透明底 WebP，宽度约 `120–240 px`）。

---

## 三、`.zip` 安全打包限制

导入 Alp 工具箱时会执行严格校验：
- 压缩包与解压后总大小均不超过 **15 MiB**，文件总数不超过 **32 个**；
- `theme.json` 必须位于压缩包根目录或唯一的 `<id>/` 单层子目录下；
- 禁止 `..`、绝对路径、反斜杠、Windows 保留文件名、加密条目或符号链接；
- 单张图片像素总量不超过 **60 MP**，仅释放 `theme.json` 中显式引用的素材文件。

---

## 四、一键校验并打包

把你的主题目录（例如 `my-custom-theme/`，内含 `theme.json` 与可选图片）整理好后运行：

```bash
python pack_theme.py ./my-custom-theme
```

脚本会自动校验字段与素材路径，生成 `my-custom-theme-v1.0.0.zip`，并在终端输出文件大小、SHA-256 以及可直接粘贴进 `catalog.json` 的 JSON 片段。

生成 `.zip` 后，打开 Alp 工具箱进入 **「设置 → 主题 → 导入 .zip」** 即可即时预览生效。如果想把作品分享给其他用户，欢迎向 [Alp 扩展中心](../../README.md) 提交 PR（请确保素材具备合法的开源或再分发授权，并在 `author` 中保留清晰署名）。
