# 飘散的烟 · 插件源

```
deb https://good4790.github.io/ ./
```

GitHub Pages 用户站点，根目录即 flat APT 源。Sileo / Zebra 添加上面那一行即可；完整包列表见站点首页或 `Packages`。

- 包总数：38（每个工作项目只保留**最终版**）
- 索引：`Packages` / `Packages.gz` / `Release`（Size、MD5、SHA256 全自动）


## 各项目源码仓库

每个工作项目一个仓库，均为 public：https://github.com/Good4790?tab=repositories

| 仓库 | 对应包 | 说明 |
| --- | --- | --- |
| [DYYY](https://github.com/Good4790/DYYY) | `com.huami.dyyy 4.0.0` | 抖音增强（底部黑块/全屏/灰条系列修复） |
| [NewTerm3-fix](https://github.com/Good4790/NewTerm3-fix) | `ws.hbang.newterm33 3.0.7` | NewTerm3 终端面板两侧遮挡修复 |
| [Sileo-roothide](https://github.com/Good4790/Sileo-roothide) | `org.coolstar.sileo 2.5.1-20` | Sileo 增强 + RootHide 构建 |
| [SwapTune-apt](https://github.com/Good4790/SwapTune-apt) | `dev.pear.swaptune 1.0.0` | SwapTune 主体与旧源维护脚本 |
| [JiboCleaner-fix](https://github.com/Good4790/JiboCleaner-fix) | `com.zaka.jibocleaner 1.7.0 / byg...jibocleaner 1.5.3-2` | 清道夫修复 |
| [BaiduTBad](https://github.com/Good4790/BaiduTBad) | `com.ps.baidutbad 2.0.0` | 百度贴吧去广告加固 |
| [ActionBarReborn-RE](https://github.com/Good4790/ActionBarReborn-RE) | `netskao.actionbarreborns 1.1-2+fix1` | ActionBar Reborn 逆向 + 键盘 dock 修复 |
| [CtCleaner](https://github.com/Good4790/CtCleaner) | `com.ct.cleaner / com.ct.probe` | CtCleaner 与探针 |
| [CTClientDonk-fix](https://github.com/Good4790/CTClientDonk-fix) | `com.custom.ctclient.donk 4.9.1.5-5` | CT 客户端 |
| [I27AnimationPort](https://github.com/Good4790/I27AnimationPort) | `com.i27port.ios27anims 0.2.0` | iOS27 动画移植 |
| [iOS27AnimsReborn-zh](https://github.com/Good4790/iOS27AnimsReborn-zh) | `com.bazik1337.ios27animsreborn 1.0.0~beta2.2+cn8` | 动画汉化重构 |
| [0SBMCacheFree](https://github.com/Good4790/0SBMCacheFree) | `com.0sbmcachefree.tweak 2.1.6` | 缓存清理 |
| [CrackLock-fix](https://github.com/Good4790/CrackLock-fix) | `com.axs.cracklock 1.0.4-fix1-arm64e` | CrackLock 修复 |
| [AppData-patch](https://github.com/Good4790/AppData-patch) | `com.iosdump.appdata 2.7.5.2 / .downgradefix` | AppData 降级修复 |
| [HammerIt-fix](https://github.com/Good4790/HammerIt-fix) | `com.lclrc.hammerit 1.7.1+r1 / com.squidforce.hammerit.netopt` | HammerIt 及网络优化 |
| [AppCacheFree](https://github.com/Good4790/AppCacheFree) | `com.piaosan.appcachefree 1.0.0` | App 缓存清理 |
| [DYAdFix](https://github.com/Good4790/DYAdFix) | `com.piaosan.dyadfix 1.0.0` | 抖音去广告 |
| [DNSFast](https://github.com/Good4790/DNSFast) | `com.piaosandeyan.dnsfast 1.1.0` | DNS 优选 |
| [KuGouSVIP](https://github.com/Good4790/KuGouSVIP) | `com.piaosanyan.kugousvip 1.6.0` | 酷狗 VIP |
| [SafariTranslate](https://github.com/Good4790/SafariTranslate) | `com.zeng.safaritranslate 1.0.0` | Safari 自动翻译 |
| [SileoArchIndicator](https://github.com/Good4790/SileoArchIndicator) | `com.zeng.sileo.archindicator 1.0.3` | Sileo 架构指示 |
| [TransLux-zh](https://github.com/Good4790/TransLux-zh) | `eg.anubistweaks.translux 1.6` | TransLux 汉化 |
| [QQAllInOne](https://github.com/Good4790/QQAllInOne) | `local.qqallinone.control 20.0` | QQ 全能控制 |
| [TweakDemo](https://github.com/Good4790/TweakDemo) | `com.example.tweakdemo 0.0.1` | Theos 示例工程 |
| [Repack-Binaries-zh](https://github.com/Good4790/Repack-Binaries-zh) | `7 个无源码项目` | 成品包归档（二进制 + 说明） |

## 维护

```sh
# 1. 把新版 deb 放进 debs/（文件名建议 包名_版本_架构.deb）
# 2. 在本仓库根目录执行
python3 scripts/regen_apt.py     # 重算索引 + 重生成 index.html
# 3. push 到 main，约 30 秒 Pages 生效
```

`scripts/gen_index.py` 也可单独跑，只重排首页。

## 目录

| 路径 | 内容 |
| --- | --- |
| `debs/` | 全部 deb |
| `Packages` `Packages.gz` `Release` | APT 索引 |
| `index.html` | 站点首页（自动生成） |
| `scripts/` | `regen_apt.py`（索引）、`gen_index.py`（首页） |
