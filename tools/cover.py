#!/usr/bin/env python3
"""Make the 1200x630 cover image for blog posts.  Usage: python3 tools/cover.py <slug> [<slug> ...]
Reads data/blog/<slug>.html, writes assets/blog/<slug>.png.  Needs: pip playwright (chromium) and Pillow."""
import json, re, os, sys, html, zlib, tempfile
from playwright.sync_api import sync_playwright
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
logo = open(R + '/data/logo.svg').read()
BG = [('#DDE8D5', '#E8502A'), ('#FBE0D6', '#201A15'), ('#FFF0C7', '#E8502A'), ('#DCE9F5', '#201A15'), ('#DDE8D5', '#201A15'), ('#FBE0D6', '#E8502A'), ('#DCE9F5', '#E8502A'), ('#FFF0C7', '#201A15')]
px = os.environ.get('HTTPS_PROXY')
with sync_playwright() as pw:
    b = pw.chromium.launch(proxy={'server': px} if px else None)
    p = b.new_page(viewport={'width': 1200, 'height': 630}, ignore_https_errors=True)
    for slug in sys.argv[1:]:
        m = json.loads(re.match(r'<!--meta (.*?) -->', open(f'{R}/data/blog/{slug}.html', encoding='utf-8').read(), re.S).group(1))
        bg, ac = BG[zlib.crc32(slug.encode()) % len(BG)]
        size = 66 if len(m['title']) < 62 else 56
        doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,700&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet"><style>body{{margin:0;width:1200px;height:630px;background:{bg};font-family:"DM Sans",sans-serif;color:#201A15;display:grid;grid-template-columns:1fr 300px;align-items:center;padding:0 64px;box-sizing:border-box;gap:30px;overflow:hidden;position:relative}}body::before{{content:"";position:absolute;width:460px;height:460px;border-radius:50%;background:#FFC94A;right:-150px;bottom:-190px;opacity:.75}}.l{{position:absolute;left:64px;top:44px;display:flex;align-items:center;gap:12px;font:700 28px "Source Serif 4",serif}}.l i{{font-style:normal;color:#E8502A}}.t{{display:inline-block;background:#201A15;color:#fff;border-radius:99px;padding:7px 18px;font-weight:700;font-size:20px;margin-bottom:20px}}h1{{font:700 {size}px/1.04 "Source Serif 4",serif;letter-spacing:-.02em;margin:0}}.e{{position:relative;z-index:1;width:270px;height:270px;border-radius:60px;background:#fff;border:6px solid #201A15;box-shadow:12px 12px 0 {ac};display:grid;place-items:center;font-size:140px;transform:rotate(4deg)}}</style></head><body><div class="l"><svg width="44" height="44" viewBox="0 0 64 64">{logo}</svg><span>WhatToBuild<i>AI</i></span></div><div style="padding-top:40px"><span class="t">{html.escape(m["tag"])}</span><h1>{html.escape(m["title"])}</h1></div><div class="e">{m["em"]}</div></body></html>'''
        with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as f: f.write(doc)
        p.goto('file://' + f.name, wait_until='networkidle'); p.evaluate('document.fonts.ready')
        out = f'{R}/assets/blog/{slug}.png'; os.makedirs(os.path.dirname(out), exist_ok=True)
        p.screenshot(path=out); Image.open(out).convert('RGB').quantize(160, method=2, dither=Image.Dither.NONE).save(out)
        os.unlink(f.name); print('cover', out, os.path.getsize(out))
    b.close()
