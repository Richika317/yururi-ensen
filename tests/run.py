#!/usr/bin/env python3
"""python3 tests/run.py <名前> [引数...]   例: python3 tests/run.py look sea farmz
ビルド→build/ をポート8100で配信→tests/<名前>.py を build/ の中で実行。画像も build/ に出る。"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = os.path.join(ROOT, 'build')
if len(sys.argv) < 2: sys.exit(__doc__)
subprocess.run([sys.executable, os.path.join(ROOT, 'build.py')], check=True)
try: subprocess.run(['node', '--check', os.path.join(B, 'all.js')], check=True)
except FileNotFoundError: print('node がないので構文チェックは省略')
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8100', '-d', B], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try: code = subprocess.run([sys.executable, '-u', os.path.join(ROOT, 'tests', sys.argv[1] + '.py'), *sys.argv[2:]], cwd=B).returncode
finally: srv.terminate()
sys.exit(code)
