# ゆるり沿線ぐらし

小さな電車で4つの町をめぐる、クォータービューのスローライフゲーム。釣り、虫とり、絵日記、服と家具、カジノ、ミニゲーム。ブラウザだけで動きます（Three.js r128）。

- 遊べるページ: https://claude.ai/artifact/6YKtT9sBBLKPchw7ZG7snc
- 続きを作る人（別のClaudeも）は、まず **[CLAUDE.md](CLAUDE.md)** を読んでください。
- 借りた曲・音・質感の出どころ: [ASSETS.md](ASSETS.md)

## 手元で動かす

```
python3 build.py
python3 -m http.server 8000 -d dist
```

http://localhost:8000 を開きます。`dist/index.html` を直接開いても遊べますが、曲と質感は読み込まれません（ブラウザの制限）。

## テスト

```
pip install playwright pillow && playwright install chromium
python3 tests/run.py features
```
