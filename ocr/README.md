# OCR 组件 · OhMyZZZ-Scanner

OhMyZZZ 通过一条龙的「仓库扫描器」（`inventory_scan`）读取仓库画面。本组件维护 OhMyZZZ 对扫描器的全部调用，以及扫描器字表和角色头像的补全。扫描器本身仍由一条龙安装，本组件不修改它的文件。

| 模块 | 内容 |
| --- | --- |
| [`ohmyzzz_ocr/adapter.py`](ohmyzzz_ocr/adapter.py) | 扫描器的注册与设置、驱动盘网格、OCR 线程、仓库页签和完整扫描 |
| [`ohmyzzz_ocr/data.py`](ohmyzzz_ocr/data.py) | 用宿主提供的游戏数据补全扫描器的套装字表，并核验可用的角色头像 |
| [`ohmyzzz_ocr/owner.py`](ohmyzzz_ocr/owner.py) | 在驱动盘详情上比对穿戴者头像 |

字表和头像取自宿主注入的同一份游戏数据。`data.py` 开头列出宿主需要提供的接口；OhMyZZZ 传入它的 `game_data`。

## 交付到 OhMyZZZ

OhMyZZZ 按提交逐字节内置 `ohmyzzz_ocr/`，位置是插件的 `drive_disc_manager/scanner_ocr/`，来源提交和每个文件的 SHA-256 记在 `drive_disc_manager/scanner_ocr.lock.json`。模块之间只用相对导入，内置后的包名不影响运行。

```powershell
# 在 OhMyZZZ 仓库根目录：从 Scanner 的某个提交同步，再离线校验
python scripts/sync_scanner_ocr.py --scanner <Scanner 克隆> --ref <提交>
python scripts/sync_scanner_ocr.py --check
```

## 测试

需要 Python 3.11、`numpy` 和 `opencv-python`，不需要一条龙和游戏。

```powershell
python ocr/tests/ocr_smoke.py
```
