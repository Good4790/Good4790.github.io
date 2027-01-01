#!/usr/bin/env python3
"""读 Packages，生成 index.html（统一按包名排序，带描述与直链）"""
import re, html

pkgs = []
cur = {}
for line in open("Packages", encoding="utf-8"):
    if not line.strip():
        if cur: pkgs.append(cur); cur = {}
        continue
    if line[0] in " \t":
        continue
    k, _, v = line.partition(":")
    cur[k.strip()] = v.strip()
if cur: pkgs.append(cur)

def card(p):
    name = html.escape(p.get("Name") or p["Package"])
    desc = html.escape(p.get("Description") or "")
    return f'''<div class="card"><h3>{name}</h3>
<p class="meta">{html.escape(p["Package"])} · {html.escape(p.get("Version",""))} · {html.escape(p.get("Architecture",""))}</p>
<p>{desc}</p>
<p><a href="{html.escape(p.get("Filename",""))}">下载 deb</a></p></div>'''

body = "\n".join(card(p) for p in sorted(pkgs, key=lambda x: x["Package"]))
page = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>飘散的烟 · 插件源</title>
<link rel="icon" href="CydiaIcon.png">
<link rel="apple-touch-icon" href="CydiaIcon.png">
<style>
:root{{color-scheme:dark}}
body{{margin:0;background:#0d1117;color:#e6edf3;font:16px/1.7 -apple-system,"PingFang SC",system-ui,sans-serif}}
h1{{font-size:24px;margin:0 0 6px}}
.avatar{{width:72px;height:72px;border-radius:16px;display:block;margin:0 0 14px;box-shadow:0 4px 14px rgba(0,0,0,.45)}}
.wrap{{max-width:820px;margin:0 auto;padding:40px 20px 80px}}
h1{{font-size:24px;margin:0 0 6px}}
p.sub{{color:#8b949e;margin:0 0 28px}}
.code{{background:#161b22;border:1px solid #30363d;border-radius:10px;padding:14px 16px;font-family:ui-monospace,Menlo,monospace;font-size:13px;color:#79c0ff;word-break:break-all}}
.card{{background:#161b22;border:1px solid #30363d;border-radius:12px;padding:16px 18px;margin:14px 0}}
.card h3{{margin:0 0 4px;font-size:16px}}
.card .meta{{color:#8b949e;font-size:13px;margin:0 0 8px}}
.card a{{color:#58a6ff;text-decoration:none}}
</style></head><body><div class="wrap">
<img class="avatar" src="CydiaIcon.png" alt="飘散的烟">
<h1>飘散的烟</h1>
<p class="sub">共 {len(pkgs)} 个包 · Sileo / Zebra 添加下面这一行即可</p>
<div class="code">deb https://good4790.github.io/ ./</div>
{body}
<p class="sub" style="margin-top:32px">索引文件：<a href="Packages">Packages</a> · <a href="Release">Release</a></p>
</div></body></html>
'''
open("index.html", "w", encoding="utf-8").write(page)
print("index.html: %d packages" % len(pkgs))
