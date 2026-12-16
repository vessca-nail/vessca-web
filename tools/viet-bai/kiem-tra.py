# -*- coding: utf-8 -*-
"""Kiểm tra bài blog: link nội bộ, dấu '!', độ dài meta (CJK = 2). Chạy từ gốc repo: python3 tools/viet-bai/kiem-tra.py"""
import json, glob, re, os, unicodedata
slugs = {os.path.basename(f)[:-5] for f in glob.glob('content/posts/*.json')}
def w(s): return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in s)
bad = 0
for f in sorted(glob.glob('content/posts/*.json')):
    d = json.load(open(f, encoding='utf-8')); s = json.dumps(d, ensure_ascii=False)
    for l in re.findall(r'/blog/([a-z0-9-]+)/', s):
        if l not in slugs: print(f, 'THIEU LINK', l); bad += 1
    if '!' in s: print(f, 'CO DAU !'); bad += 1
    for lang, o in [('vi', d)] + list(d.get('i18n', {}).items()):
        if w(o.get('metaTitle', '')) > 60: print(f, lang, 'metaTitle', w(o['metaTitle'])); bad += 1
        if w(o.get('metaDescription', '')) > 158: print(f, lang, 'metaDesc', w(o['metaDescription'])); bad += 1
print('loi:', bad)
