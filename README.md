# 飘散的烟 · 插件源

```
deb https://good4790.github.io/ ./
```

GitHub Pages 用户站点，根目录即 flat APT 源。Sileo / Zebra 添加上面那一行即可；完整包列表见站点首页或 `Packages`。

- 包总数：38（每个工作项目只保留**最终版**）
- 索引：`Packages` / `Packages.gz` / `Release`（Size、MD5、SHA256 全自动）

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
