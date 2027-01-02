# 飘散的烟 · 插件源

```
deb https://good4790.github.io/ ./
```

GitHub Pages 用户站点，根目录即 flat APT 源。Sileo / Zebra 添加上面那一行即可；完整包列表见站点首页或 `Packages`。

- 包总数：22（每个工作项目只保留**最终版**；已从仓库删掉的包不再索引）
- 索引：`Packages` / `Packages.gz` / `Release`（Size、MD5、SHA256 全自动）
- 已下架的包：其 deb 已从 `debs/` 删除，索引与首页同步剔除；对应源码仓库保留不动


## 各项目源码仓库

每个工作项目一个仓库，均为 public：https://github.com/Good4790?tab=repositories

| 仓库 | 对应包 | 说明 |
| --- | --- | --- |
| [0SBMCacheFree](https://github.com/Good4790/0SBMCacheFree) | `com.0sbmcachefree.tweak 2.1.6` | 缓存清理 |
| [ActionBarReborn-RE](https://github.com/Good4790/ActionBarReborn-RE) | `netskao.actionbarreborns 1.1-2+fix3` | ActionBar Reborn 逆向 + 键盘 dock 修复（Dopamine-Roothide/ElleKit 适配） |
| [AppCacheFree](https://github.com/Good4790/AppCacheFree) | `com.piaosan.appcachefree 1.0.0` | App 缓存清理 |
| [AppData-patch](https://github.com/Good4790/AppData-patch) | `com.iosdump.appdata.downgradefix 0.1` / `com.iosdump.appdata 2.7.5.2` | AppData 降级修复 |
| [BaiduTBad](https://github.com/Good4790/BaiduTBad) | `com.ps.baidutbad 2.0.1` | 百度贴吧去广告 + 界面精简（RootHide/ElleKit） |
| [CtCleaner](https://github.com/Good4790/CtCleaner) | `com.ct.cleaner 1.0.0` / `com.ct.probe 1.0.0-1+debug` | CtCleaner 与探针 |
| [DNSFast](https://github.com/Good4790/DNSFast) | `com.piaosandeyan.dnsfast 1.1.0` | DNS 优选 |
| [DYYY](https://github.com/Good4790/DYYY) | `com.huami.dyyy 4.0.0` | 抖音增强（底部黑块/全屏/灰条系列修复） |
| [HammerIt-fix](https://github.com/Good4790/HammerIt-fix) | `com.lclrc.hammerit 1.7.1+r1` / `com.squidforce.hammerit.netopt 1.0.2` | HammerIt 及网络优化 |
| [iOS27Anims-RootHide](https://github.com/Good4790/iOS27Anims-RootHide) | `com.bazik1337.ios27animsreborn 1.0.0-2` | iOS27 Animations 隐根修复（补钩器补齐漏挂钩子） |
| [JiboCleaner-fix](https://github.com/Good4790/JiboCleaner-fix) | `byg.iosios.net.jibocleaner 1.5.3-2` / `com.zaka.jibocleaner 1.7.0` | 清道夫修复 |
| [KuGouSVIP](https://github.com/Good4790/KuGouSVIP) | `com.piaosanyan.kugousvip 1.6.0` | 酷狗 VIP |
| [NewTerm3-fix](https://github.com/Good4790/NewTerm3-fix) | `ws.hbang.newterm33 3.0.7` | NewTerm3 终端面板两侧遮挡修复 |
| [QQAllInOne](https://github.com/Good4790/QQAllInOne) | `local.qqallinone.control 20.0` | QQ 全能控制 |
| [SafariTranslate](https://github.com/Good4790/SafariTranslate) | `com.zeng.safaritranslate 1.0.0` | Safari 自动翻译 |
| [Sileo-roothide](https://github.com/Good4790/Sileo-roothide) | `org.coolstar.sileo 2.5.1-20` | Sileo 增强 + RootHide 构建 |
| [SileoArchIndicator](https://github.com/Good4790/SileoArchIndicator) | `com.zeng.sileo.archindicator 1.0.3` | Sileo 架构指示 |
| [SwapTune-apt](https://github.com/Good4790/SwapTune-apt) | `dev.pear.swaptune 1.0.0` | SwapTune 主体与旧源维护脚本 |
| [TransLux-zh](https://github.com/Good4790/TransLux-zh) | `eg.anubistweaks.translux 1.6` | TransLux 汉化 |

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
