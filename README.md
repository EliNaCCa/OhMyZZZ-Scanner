# OhMyZZZ-Scanner

**绝区零库存读取工具。** 国服组件由 OhMyZZZ 管理，国际服工具可将库存导入 Zenless Optimizer。

**[国服 1.0.0](https://github.com/EliNaCCa/OhMyZZZ-Scanner/releases/tag/cn-reader-v1.0.0)** · **[国际服下载](https://github.com/pingwinekZ/zzz_packet_capture_0delay/releases)** · **[OhMyZZZ 插件](https://github.com/EliNaCCa/OhMyZZZ)**

## 选择服务器

| | 国服 | 国际服 |
| --- | --- | --- |
| **平台** | Windows x64 | Windows / Linux x64 |
| **使用方式** | 在一条龙的 OhMyZZZ 中启动并核对库存 | 在 `zzzgui` 中读取库存，导出到配装器 |
| **验证范围** | 1.0.0 已实机登录并核对 1,434 张驱动盘 | 上游文档记录支持 `OSPRODWin3.3.0` |
| **详细说明** | [国服读取器](cn_reader/README.md) | [国际服上游](https://github.com/pingwinekZ/zzz_packet_capture_0delay) |

## 国服 · 在一条龙里使用

1. 安装 OhMyZZZ 0.4.2 或更新版本，切到国服账号。
2. 在「规则」点「更新规则」检查读取器版本，再到「设置 → 运行设置」点「打开读取器」。
3. 登录游戏，库存就绪后回「仓库」点「读取仓库」核对张数。[网络读取指南](https://github.com/EliNaCCa/OhMyZZZ/blob/drive-disc-manager/docs/network-reader.md)

## 国际服 · 使用独立界面

![国际服读取器界面，包含库存统计和变更记录](https://github.com/user-attachments/assets/d01620eb-4c59-49fb-b211-604919b1dfb0)

*国际服读取器界面，截图来自上游项目。*

从国际服发布页选择对应平台的安装包。通过 `Live export` 将库存送到配装器，或用 `Copy ZOD JSON` 导出库存。各平台的权限和依赖见上游使用说明。[国际服下载与使用说明](https://github.com/pingwinekZ/zzz_packet_capture_0delay) · [Zenless Optimizer](https://pingwinekz.github.io/zenless-optimizer-0delay/)

## 开发与维护

| 目录 | 内容 |
| --- | --- |
| [`ocr/`](ocr/README.md) | 仓库 OCR 接口、上游扫描器适配、套装字表和穿戴者识别 |
| [`cn_reader/`](cn_reader/README.md) | 国服 Windows 构建、源码锁和独立发布 |
| [`rust/`](rust/README.md) | 国际服 Rust 工程与平台构建说明（上游英文技术文档） |

国际服工具沿用 MIT 许可，国服读取器和对应源码使用 AGPL-3.0-only。感谢两个上游项目及其贡献者。[MIT 许可证](LICENSE) · [国际服上游](https://github.com/pingwinekZ/zzz_packet_capture_0delay) · [国服上游](https://github.com/Treageer/zzz-drive-exporter)
