#!/usr/bin/env python3
"""src/ をつないで 1枚の index.html にする。
  python3 build.py   → dist/（公開用: index.html + audio/ + tex/） と build/（テスト用: test.html）
"""
import os, re, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
r = lambda f: open(os.path.join(ROOT, 'src', f), encoding='utf-8').read()
CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'

def page():
    s = r('head.html').replace('/*UI2*/', r('ui2.css'))
    s += r('0m.js')
    s += r('1.js').replace('/*CHAR*/', r('rig.js') + r('char.js'))
    s += r('furn2.js')
    s += r('1b.js').replace('function drawItem(', r('fish2.js') + 'function drawItem(', 1)
    s += r('2.js').replace('/*WORLD2*/', r('world2.js') + r('air.js')).replace('/*SHOPS*/', r('2b.js'))
    s += r('3.js')
    s += r('4.js').replace('/*UIJS*/', r('ui2.js') + r('wear.js') + r('drop.js')).replace('/*BAG*/', r('4b.js') + r('bug.js'))
    return s + '\n</script></body></html>\n'

def put(d, name, text):
    d = os.path.join(ROOT, d); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, name), 'w', encoding='utf-8').write(text)
    for k in ('audio', 'tex'):
        shutil.rmtree(os.path.join(d, k), ignore_errors=True)
        shutil.copytree(os.path.join(ROOT, 'public', k), os.path.join(d, k))

if __name__ == '__main__':
    s = page(); put('dist', 'index.html', s)
    hooks = open(os.path.join(ROOT, 'tests', 'hooks.js'), encoding='utf-8').read()
    assert CDN in s and '/*TEST*/' in s
    t = s.replace(CDN, 'three.min.js').replace('/*TEST*/', hooks)
    t = re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>', '', t)
    put('build', 'test.html', t)
    shutil.copy(os.path.join(ROOT, 'vendor', 'three.min.js'), os.path.join(ROOT, 'build'))
    js = '\n'.join(re.findall(r'<script>\n(.*?)</script>', s, re.S)); open(os.path.join(ROOT, 'build', 'all.js'), 'w', encoding='utf-8').write(js)
    print('ok', len(s), 'chars')
