# 国服读取器 · OhMyZZZ-Scanner

Windows x64 国服库存读取组件。OhMyZZZ 负责下载、校验和启动，Scanner 负责构建和发布。

**[下载 1.0.0](https://github.com/EliNaCCa/OhMyZZZ-Scanner/releases/tag/cn-reader-v1.0.0)** · **[Scanner 首页](../README.md)** · **[OhMyZZZ 使用指南](https://github.com/EliNaCCa/OhMyZZZ/blob/drive-disc-manager/docs/network-reader.md)**

## 在一条龙里使用

1. 打开 OhMyZZZ 0.4.2 或更新版本，切到国服账号。
2. 在「规则」点「更新规则」，校验通过后到「运行设置」点「打开读取器」。
3. 登录游戏，库存就绪后回「仓库」点「读取仓库」，核对本轮张数。

1.0.0 已在实机登录中读取并核对 1,434 张驱动盘。[验收记录](https://github.com/EliNaCCa/OhMyZZZ/blob/drive-disc-manager/docs/player-requirements.md)

## 构建和发布

使用 Windows x64、MSVC、Git、Python 3.11+ 和 `rustup`。从 Scanner 仓库根目录运行，`--work-dir` 指向尚不存在的目录。

```powershell
python cn_reader/build.py --tag cn-reader-v1.0.0 --work-dir .build/cn-reader-1.0.0 --output-dir dist/cn-reader
```

| 发布资产 | 内容 |
| --- | --- |
| `ohmyzzz-cn-reader-1.0.0-windows-x86_64.zip` | 程序、校验清单、来源和许可声明 |
| `ohmyzzz-cn-reader-1.0.0-source.zip` | 程序对应的上游源码、依赖锁和许可证 |

构建按锁定的上游提交和 Rust 工具链执行。`cn-reader-vX.Y.Z` 是国服读取器的独立发布标签。程序与对应源码按 AGPL-3.0-only 一起发布。[源码锁](lock.json) · [发布工作流](../.github/workflows/cn-reader-release.yml) · [国服上游](https://github.com/Treageer/zzz-drive-exporter)
