# 借りた素材

ゲームに入れた曲・音・質感は、どれも入手元で CC0（クレジット不要）とされていたものです。ゲーム内の「手帳 → せってい → お借りした素材」にも載せています。

| ファイル | もとの作品 | 作者 | 入手元 |
|---|---|---|---|
| m_sea | JRPG Pack #2 Towns「Sunshine Coast」 | Juhani Junkala | https://opengameart.org/content/jrpg-pack-2-towns |
| m_farm / m_home / m_title / m_night | JRPG Pack #4 Calm「Summer Memories」「A Place I Call Home」「Childhood Friends」「Innocence」 | Juhani Junkala | https://opengameart.org/content/jrpg-pack-4-calm |
| m_city | Village, 2018 | Komiku | https://opengameart.org/content/village-2018 |
| m_snow / m_shop | land of snow / peaceful town | haruta | https://opengameart.org/content/land-of-snow |
| m_casino | Smol jazzy beat | Spring Spring | https://opengameart.org/content/smol-jazzy-beat |
| a_semi a_wave a_bird a_wind a_cri | セミ・波・鳥・風・コオロギの録音 | Siobhan Leachman、RandomMind、isaiah658、Wolfgang_、Luke.RUSTLTD | https://github.com/BrenoBertucci/Terrarium の assets/audio/CREDITS.md |
| s_step | 草の足音 | Fantozzi | 同上 |
| そのほかの s_* | SFX Kit | Wyzowl | https://github.com/wyzowl/sfx-kit （npm: @fastmotion/sfx） |
| tex/* | fine_grained_wood, worn_rock_natural_01, granular_concrete, white_stucco, rough_linen, thatch_roof_angled, japanese_cedar_bark, leafy_grass, park_dirt, coast_sand_01, farm_soil | Poly Haven | https://polyhaven.com/textures |

曲は OpenGameArt の CC0 作品の写し（GitHub の zuujis-cc0/opengameart-music-N）から入手しました。m_city と m_casino は配布ページを直接は開けておらず、写しの記載だけを根拠に CC0 としています。販売や大きな公開をする前に、上の配布ページで確かめてください。

`vendor/three.min.js` は Three.js r128（MIT）。テスト専用で、公開ページは cdnjs から読みます。フォントは Google Fonts。

## 加工のしかた

- 曲: `ffmpeg -i 元 -vn -af "loudnorm=I=-20:TP=-2:LRA=9,aresample=44100" -ac 2 -b:a 112k -map_metadata -1 m_x.mp3`。`-vn` は必須（m_city でジャケット画像が混ざり、ファイルが倍になった）。
- 環境音: `loudnorm=I=-24〜-26`、モノラル 80k。SE: モノラル 96k。
- 曲を替えたら `src/wear.js` の `DUR`（ループの長さ・秒）も必ず直す。
- 質感: `tools/make_textures.py`。写真から「細かい濃淡・凹凸・粗さ」だけを抜き、7枚を縦に並べた `detail.jpg` にする。並び順は `src/0m.js` のシェーダーの `ly` と対応。
