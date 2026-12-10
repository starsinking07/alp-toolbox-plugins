# Alp 扩展中心

Alp 工具箱是黑鲨风神 Pro（BRB02）和黑鲨风神（BRB03）的 Windows 桌面伴侣。日常散热控制由主程序提供，想加功能时再安装扩展。[Alp 工具箱](https://github.com/starsinking07/alp-toolbox)

[浏览扩展发布](https://github.com/starsinking07/alp-toolbox-plugins/releases)

## 性能浮窗

玩游戏时，在小窗里看帧率、CPU / GPU 温度和散热器转速。也可以只显示硬件读数。

**[下载性能浮窗 1.0.0](https://github.com/starsinking07/alp-toolbox-plugins/releases/download/performance-overlay-v1.0.0/Alp-Performance-Overlay-setup-v1.exe)** · Windows x64 · 约 278 KiB · [版本说明与附件](https://github.com/starsinking07/alp-toolbox-plugins/releases/tag/performance-overlay-v1.0.0)

适用于提供「设置 → 扩展」的 Alp 0.2.2 Beta v8 Preview。推荐在桌面或无边框窗口化游戏中使用。[显示项与常见问题](plugins/performance-overlay/README.md)

<details>
<summary>查看安装包 SHA-256</summary>

6e3e6a771661e03b2be152366b444c678626bf55a55c9defa5e9b42757f7c6e3

[完整校验清单](https://github.com/starsinking07/alp-toolbox-plugins/releases/download/performance-overlay-v1.0.0/SHA256SUMS.txt)

</details>

## 安装、启用和卸载

1. 下载并校验扩展安装包，双击完成安装。
2. 从托盘右键退出 Alp 工具箱，再重新打开。
3. 在「设置 → 扩展」开启性能浮窗，选择想看的读数。

想移除时，先从托盘退出 Alp，再到 Windows 的「已安装的应用」卸载 **Alp 性能浮窗扩展**。重新打开工具箱即可看到更新后的安装状态。

## 游戏帧率从哪里来

PresentMon 读取 Windows ETW 的呈现事件，采帧对游戏进程零注入。采集器随扩展独立安装，工具箱在启用前对照内置 SHA-256 核验官方采集器。

## 官方主题库

收录 6 套 IP 风格主题包（**Cyberpunk 2077 / Doro / 耄耋 / Hatsune Miku / 小八 / 蜡笔小新**），适用于 **Alp 工具箱 `v0.2.3-beta-1209 r4` 及以上版本**，可在「设置 → 主题 → 主题下载」中一键拉取与 SHA-256 校验安装，也可手动导入 `.zip`。[浏览全部 6 套主题与校验清单](themes/README.md)

> **原作者致谢**：上述 6 套主题均借鉴并改编自 **[Eureka-o](https://github.com/Eureka-o)** 维护的开源仓库 **[Eureka-o/FanControl-Plugins](https://github.com/Eureka-o/FanControl-Plugins/tree/main/themes)**，感谢原作者 **Eureka-o** 的创意与开源分享。

## 制作自己的主题（手工 / AI 通用）

仓库内置了完整的 `alp-theme/v1` 主题起步模板、AI 生成提示词与一键校验打包脚本，可直接改色配图，或把提示词发给 AI 快速生成可导入的 `.zip` 主题包。[主题制作模板](templates/theme-template/README.md) · [喂给 AI 的 Prompt](templates/theme-template/AI-PROMPT.md) · [清单示例](templates/theme-template/theme.json)

## 为 Alp 做一个扩展

从独立安装和卸载开始，接入 Alp 的扩展卡片，再提交清单与校验结果。[开发指南](docs/plugin-dev-guide.md) · [起步模板](templates/extension-template/README.md)
