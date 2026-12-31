# 飘散的烟 · 插件源

```
deb https://good4790.github.io/ ./
```

GitHub Pages 用户站点，根目录即 flat APT 源。Sileo / Zebra 添加上面那一行即可。

| 包 | 版本 | 架构 | 说明 |
| --- | --- | --- | --- |
| `dev.pear.swaptune` | 1.0.0 | arm64e | SwapTune：memorystatus / swap 内核参数 |
| `org.coolstar.sileo` | 2.5.1-20 | arm64e | Sileo RootHide 构建（汉化/日志过滤/dpkg 字段与中断修复/架构指示） |
| `netskao.actionbarreborns` | 1.1-2+fix1 | arm64e | ActionBar Reborn 键盘 dock 按钮 + 「弹出不显示」修复 |
| `ws.hbang.newterm33` | 3.0.7 | arm64e | NewTerm3 汉化版（面板遮挡/截断修复） |
| `com.huami.dyyy` | 4.0.0 | arm64 | DYYY（抖音 41.7.0 适配） |

## 维护

1. 新 deb 放进 `debs/`；
2. 在本仓库根目录执行 `python3 scripts/regen_apt.py`；
3. push 到 `main`，Pages 自动重建（约 30 秒）。

脚本会重算 `Packages`、`Packages.gz`、`Release`（Size / MD5 / SHA256 全自动）。
