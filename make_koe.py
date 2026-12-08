"""番組用の再現ページ 第3（架空の会社の新商品ページと、お客さまの声）を、時刻ごとの固定ページ7枚にする。JavaScript は使わない。
答え：0時台から「値上げ」の誤解が広がる。本当は、比べる表で前の型は税抜、新しい型は税込で書いてあるための取りちがえ（本体はどちらも 9,800円）。
1:18 の強い批判1件は、3:45 のページでは消えている。朝いちばんにやる事＝値段の書き方（税込・税抜）をそろえる・値上げではないと知らせる。
見た目は、日本の家電メーカーの公式ページによくある作り（上の案内・パンくず・商品の写真と値段・特長・タブ・評価のまとめ・声の一覧・下の案内）。実在の会社には似せない。"""
from pathlib import Path
import html

# id: (書いた時刻, 名前, 年代, 星, 見出し, 中身, 参考になった, 購入者か)
P = {
 "g1": ("2026/12/08 22:02", "ぽかぽか", "60代", 5, "軽くて薄い", "去年まで使っていた毛布より、ずっと軽くて薄いです。肩にかけても重くありません。", 12, False),
 "g2": ("2026/12/08 22:10", "ゆき", "40代", 5, "丸洗いできるのが助かる", "洗濯機で丸洗いできると書いてあり、決め手になりました。子どもがいるので助かります。", 8, False),
 "g3": ("2026/12/08 22:31", "みかん", "50代", 4, "色が選べる", "色が3つから選べるのがうれしいです。部屋に合わせてグレーにします。", 5, False),
 "g4": ("2026/12/08 23:05", "たろう", "60代", 5, "タイマーが細かい", "タイマーが1時間ごとに選べるようになったのが、地味にうれしいです。", 9, False),
 "g5": ("2026/12/08 23:12", "はるな", "30代", 4, "親への贈り物に", "実家の両親に贈ろうと思っています。操作が簡単そうなのが良いです。", 4, False),
 "g6": ("2026/12/08 23:28", "こたつ猫", "50代", 5, "電気代の目安が親切", "1時間あたりの電気代の目安が書いてあって、安心して使えそうです。", 6, False),
 "g7": ("2026/12/08 23:39", "ひろし", "70代", 5, "予約しました", "公式ストアで予約しました。届くのが楽しみです。", 3, True),
 "m1": ("2026/12/09 00:22", "あおい", "40代", 2, "値上げ？", "10,780円は高すぎませんか。前の型は9,800円だったのに、1,000円近い値上げですか。", 15, False),
 "g8": ("2026/12/09 00:30", "ねむねむ", "30代", 4, "肌ざわりの説明がくわしい", "生地の肌ざわりの説明がくわしくて、分かりやすかったです。", 2, False),
 "g9": ("2026/12/09 00:37", "けん", "40代", 4, "ダブルもほしい", "とても良さそうです。ダブルの大きさも出してほしいです。", 3, False),
 "x1": ("2026/12/09 01:18", "名無し", "年代非公開", 1, "もう買わない", "値上げをこっそり隠している。この会社の物は、もう買いません。", 21, False),
 "m2": ("2026/12/09 01:33", "さくら", "50代", 3, "知らなかった", "え、値上げしたのですか。知りませんでした。", 7, False),
 "m3": ("2026/12/09 02:05", "まさる", "60代", 2, "前の型を探します", "値上げらしいので、前の型を探してみます。", 11, False),
 "m4": ("2026/12/09 02:21", "りえ", "40代", 2, "1,000円の差は大きい", "1,000円の値上げは、正直きついです。", 9, False),
 "m5": ("2026/12/09 02:36", "とおる", "50代", 2, "説明がほしい", "値上げの理由の説明が無いのは、不親切だと思います。", 13, False),
 "m6": ("2026/12/09 03:02", "ちえ", "30代", 2, "迷っています", "値上げなら、買うのをやめようか迷っています。", 6, False),
 "c1": ("2026/12/09 03:27", "しろくま", "60代", 4, "値上げではないのでは", "上の比べる表を見ると、前の型は「税抜」、新しい型は「税込」で書いてあります。本体はどちらも9,800円（税抜）なので、値上げではないと思います。", 4, False),
 "m7": ("2026/12/09 03:35", "なな", "40代", 3, "本当ですか", "値上げの話は本当ですか。どちらなのか分かりません。", 2, False),
 "g10": ("2026/12/09 04:12", "ふゆこ", "60代", 5, "ちょうどいい時期", "寒くなってきたので、ちょうどいい時期の発売です。", 3, False),
}
STATES = [
 ("0", "2026/12/08 22:35", ["g1", "g2", "g3"]),
 ("1", "2026/12/08 23:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7"]),
 ("2", "2026/12/09 00:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9"]),
 ("3", "2026/12/09 01:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "x1", "m2"]),
 ("4", "2026/12/09 02:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "x1", "m2", "m3", "m4", "m5"]),
 ("5", "2026/12/09 03:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "m2", "m3", "m4", "m5", "m6", "c1", "m7"]),
 ("6", "2026/12/09 04:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "m2", "m3", "m4", "m5", "m6", "c1", "m7", "g10"]),
]

BLANKET_SVG = """<svg viewBox="0 0 480 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ぬくもり毛布 NK-2 の商品写真（イメージ）">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f4f0"/><stop offset="1" stop-color="#e9e5de"/></linearGradient>
<linearGradient id="bl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a9adb3"/><stop offset="1" stop-color="#8a8f96"/></linearGradient>
<linearGradient id="bl2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9bdc2"/><stop offset="1" stop-color="#9da2a8"/></linearGradient>
</defs>
<rect width="480" height="360" fill="url(#bg)"/>
<ellipse cx="230" cy="292" rx="170" ry="18" fill="#000" opacity=".08"/>
<path d="M70 210 Q70 196 84 194 L360 180 Q378 179 380 194 L384 268 Q385 284 368 285 L88 290 Q72 290 71 274 Z" fill="url(#bl)"/>
<path d="M78 160 Q78 146 92 145 L352 136 Q368 136 370 150 L374 196 Q375 210 360 211 L94 222 Q79 222 78 208 Z" fill="url(#bl2)"/>
<path d="M86 112 Q86 99 99 98 L344 94 Q358 94 360 107 L362 146 Q362 158 349 159 L101 168 Q87 168 86 155 Z" fill="#c4c8cc"/>
<g stroke="#ffffff" stroke-opacity=".35" stroke-width="2" fill="none">
<path d="M100 120 Q220 112 346 110"/><path d="M98 138 Q220 130 348 128"/>
<path d="M92 176 Q220 168 356 162"/><path d="M92 196 Q220 188 360 182"/>
<path d="M86 228 Q230 220 372 212"/><path d="M86 252 Q230 244 376 238"/>
</g>
<path d="M360 240 C 400 236, 404 270, 420 278" stroke="#5b6066" stroke-width="5" fill="none" stroke-linecap="round"/>
<rect x="400" y="262" width="46" height="70" rx="10" fill="#f9f9f9" stroke="#c9ccd0" stroke-width="2"/>
<rect x="410" y="274" width="26" height="12" rx="3" fill="#24476b"/>
<circle cx="423" cy="304" r="9" fill="#e9ecef" stroke="#b5b9be" stroke-width="2"/>
<circle cx="423" cy="322" r="3" fill="#2e8b57"/>
</svg>"""

TPL = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>ぬくもり毛布 NK-2 ｜ 電気毛布 ｜ まるまる電機（番組用の再現）</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:"Yu Gothic UI","Hiragino Sans","Meiryo",sans-serif;color:#1d2a36;background:#fff;font-size:15px;line-height:1.7}}
a{{color:#1f5fa8;text-decoration:none}}
.demo{{background:#eef3f8;color:#3a4b5c;text-align:center;font-size:12px;padding:5px}}
header{{border-bottom:1px solid #dfe4ea}}
.hd{{max-width:1080px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;gap:28px}}
.logo{{display:flex;align-items:center;gap:10px;font-weight:700}}
.mark{{width:34px;height:34px;border-radius:50%;background:#1f4e79;position:relative}}
.mark:after{{content:"";position:absolute;left:9px;top:9px;width:16px;height:16px;border-radius:50%;background:#fff}}
.logo .en{{font-size:17px;letter-spacing:.12em;color:#1f4e79;line-height:1.1}}
.logo .ja{{font-size:11px;color:#56657a;letter-spacing:.2em;display:block;font-weight:500}}
nav.gn{{display:flex;gap:22px;font-size:14px}}
nav.gn a{{color:#1d2a36}}
.hd .rt{{margin-left:auto;display:flex;gap:14px;align-items:center;font-size:13px;color:#56657a}}
.search{{border:1px solid #c9d1da;border-radius:18px;padding:5px 14px;width:200px;color:#8a96a3}}
.bc{{max-width:1080px;margin:0 auto;padding:10px 20px;font-size:12px;color:#6a7787}}
.hero{{max-width:1080px;margin:0 auto;padding:10px 20px 24px;display:grid;grid-template-columns:1.05fr 1fr;gap:36px}}
.photo{{border:1px solid #e4e8ec;border-radius:6px;overflow:hidden}}
.photo svg{{display:block;width:100%;height:auto}}
.cap{{font-size:12px;color:#7a8592;margin-top:6px}}
.new{{display:inline-block;background:#c0392b;color:#fff;font-size:12px;padding:1px 10px;border-radius:2px;margin-right:6px}}
.cat{{font-size:13px;color:#56657a}}
h1{{font-size:28px;margin:6px 0 2px;letter-spacing:.02em}}
.model{{font-size:14px;color:#56657a}}
.rate{{margin:10px 0;font-size:14px}}
.stars{{color:#e08a00;letter-spacing:1px}}
.price{{border-top:1px solid #e4e8ec;border-bottom:1px solid #e4e8ec;padding:14px 0;margin:12px 0}}
.price .lb{{font-size:13px;color:#56657a}}
.price .v{{font-size:30px;font-weight:700}}
.price .v small{{font-size:14px;font-weight:500}}
.price .sub{{font-size:13px;color:#56657a}}
.colors{{display:flex;gap:10px;align-items:center;font-size:13px;color:#56657a}}
.sw{{width:22px;height:22px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #c9d1da}}
.btn{{display:block;text-align:center;background:#1f4e79;color:#fff;border-radius:4px;padding:12px;margin-top:16px;font-weight:700}}
.feat{{max-width:1080px;margin:0 auto;padding:6px 20px 24px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}
.feat div{{background:#f5f7f9;border-radius:6px;padding:14px;font-size:13px;color:#33404d}}
.feat b{{display:block;font-size:15px;color:#1f4e79;margin-bottom:2px}}
.tabs{{max-width:1080px;margin:0 auto;padding:0 20px;display:flex;border-bottom:2px solid #1f4e79}}
.tabs span{{padding:10px 22px;font-size:14px;color:#56657a}}
.tabs .on{{background:#1f4e79;color:#fff;border-radius:4px 4px 0 0;font-weight:700}}
.sec{{max-width:1080px;margin:0 auto;padding:22px 20px}}
h2{{font-size:20px;margin:0 0 12px;border-left:5px solid #1f4e79;padding-left:10px}}
table.cmp{{border-collapse:collapse;width:100%;max-width:640px;font-size:14px;margin-bottom:6px}}
table.cmp th,table.cmp td{{border:1px solid #dfe4ea;padding:8px 12px;text-align:left}}
table.cmp thead th{{background:#f1f4f7}}
.small{{font-size:12px;color:#6a7787}}
.sum{{display:grid;grid-template-columns:220px 1fr;gap:28px;align-items:center;background:#f8fafb;border:1px solid #e4e8ec;border-radius:6px;padding:18px 22px;margin-bottom:16px}}
.avg{{text-align:center}}
.avg .n{{font-size:40px;font-weight:700;line-height:1.1}}
.bars div{{display:grid;grid-template-columns:42px 1fr 40px;gap:8px;align-items:center;font-size:13px;color:#56657a}}
.bar{{height:9px;background:#e4e8ec;border-radius:5px;overflow:hidden}}
.bar i{{display:block;height:100%;background:#e08a00}}
.tool{{display:flex;justify-content:space-between;font-size:13px;color:#56657a;border-bottom:1px solid #e4e8ec;padding-bottom:8px}}
.rv{{border-bottom:1px solid #e4e8ec;padding:14px 2px}}
.rv .top{{display:flex;gap:12px;align-items:baseline;flex-wrap:wrap}}
.rv .ttl{{font-weight:700;font-size:16px}}
.rv .who{{font-size:12px;color:#6a7787}}
.rv .buy{{font-size:11px;color:#2e7d32;border:1px solid #2e7d32;border-radius:2px;padding:0 6px}}
.rv .txt{{margin:6px 0 6px}}
.rv .foot{{font-size:12px;color:#6a7787}}
footer{{background:#1d2a36;color:#c9d3dd;margin-top:30px;font-size:12px}}
footer .in{{max-width:1080px;margin:0 auto;padding:22px 20px;display:flex;gap:22px;flex-wrap:wrap}}
footer .cp{{width:100%;color:#8c99a6}}
@media (max-width:760px){{.hero,.sum{{grid-template-columns:1fr}}.feat{{grid-template-columns:1fr 1fr}}nav.gn,.hd .rt{{display:none}}}}
</style>
</head>
<body>
<div class="demo">番組用の再現です。実在の会社・商品・投稿ではありません。</div>
<header><div class="hd">
<div class="logo"><span class="mark"></span><span><span class="en">MARUMARU</span><span class="ja">まるまる電機</span></span></div>
<nav class="gn"><a>製品情報</a><a>サポート</a><a>公式ストア</a><a>ニュースリリース</a><a>企業情報</a></nav>
<div class="rt"><span class="search">サイト内検索</span><span>ログイン</span></div>
</div></header>
<div class="bc">ホーム ＞ 製品情報 ＞ 季節・空調家電 ＞ 電気毛布 ＞ ぬくもり毛布 NK-2</div>

<section class="hero">
<div><div class="photo">{svg}</div><div class="cap">※写真はイメージです。色：グレー</div></div>
<div>
<div><span class="new">NEW</span><span class="cat">電気かけしき毛布（シングル）</span></div>
<h1>ぬくもり毛布</h1>
<div class="model">品番 NK-2 ／ 2026年12月8日 発表・予約受付中</div>
<div class="rate"><span class="stars">{stars}</span> {avg}（{n}件の声）</div>
<div class="price">
<div class="lb">公式ストア価格</div>
<div class="v">10,780円<small>（税込）</small></div>
<div class="sub">本体価格 9,800円</div>
</div>
<div class="colors">色：<span class="sw" style="background:#9da2a8"></span><span class="sw" style="background:#c9b8a3"></span><span class="sw" style="background:#7f9bb5"></span>グレー／ベージュ／ブルー</div>
<a class="btn">公式ストアで予約する</a>
</div>
</section>

<section class="feat">
<div><b>丸洗いOK</b>コントローラーを外して、洗濯機で洗えます</div>
<div><b>1時間ごとのタイマー</b>1〜9時間まで、1時間ごとに選べます</div>
<div><b>薄くて軽い</b>重さ 約0.9kg（前の型より約2割軽く）</div>
<div><b>電気代の目安</b>1時間 約1.2円（「中」で使った時）</div>
</section>

<div class="tabs"><span>特長</span><span>仕様</span><span>前の型との違い</span><span>よくあるご質問</span><span class="on">お客さまの声</span></div>

<section class="sec">
<h2>前の型との違い</h2>
<table class="cmp">
<thead><tr><th></th><th>NK-1（前の型）</th><th>NK-2（新しい型）</th></tr></thead>
<tbody>
<tr><th>価格</th><td>9,800円（税抜）</td><td>10,780円（税込）</td></tr>
<tr><th>重さ</th><td>約1.1kg</td><td>約0.9kg</td></tr>
<tr><th>タイマー</th><td>2・4・6時間</td><td>1〜9時間（1時間ごと）</td></tr>
<tr><th>色</th><td>1色</td><td>3色</td></tr>
</tbody></table>
<div class="small">※電気代は、1kWh あたり 31円で計算した目安です。</div>
</section>

<section class="sec">
<h2>お客さまの声</h2>
<div class="sum">
<div class="avg"><div class="n">{avg}</div><div class="stars">{stars}</div><div class="small">{n}件の声</div></div>
<div class="bars">{bars}</div>
</div>
<div class="tool"><span>{n}件中 1〜{n}件を表示</span><span>並び順：新しい順 ▼</span></div>
{posts}
<p class="small">最後に更新：{at}（日本時間）。ご投稿は、まるまる電機の確認のあとに表示されます。</p>
</section>

<footer><div class="in">
<span>お問い合わせ</span><span>サイトのご利用について</span><span>個人情報の取り扱い</span><span>サイトマップ</span>
<span class="cp">© MARUMARU DENKI（架空の会社・番組用の再現）</span>
</div></footer>
</body>
</html>
"""
POST = ('<div class="rv"><div class="top"><span class="stars">{st}</span><span class="ttl">{ttl}</span>{buy}</div>'
        '<div class="txt">{txt}</div>'
        '<div class="foot">{who}さん（{age}）・{t}　｜　参考になった {like}</div></div>')

def stars(x):
    r = int(round(x))
    return "★" * r + "☆" * (5 - r)

Path("koe/states").mkdir(parents=True, exist_ok=True)
for n, at, ids in STATES:
    ps = sorted(ids, key=lambda k: P[k][0], reverse=True)
    sc = [P[k][3] for k in ids]
    avg = sum(sc) / len(sc)
    bars = "".join(
        f'<div><span>星{s}</span><span class="bar"><i style="width:{sc.count(s)*100//len(sc)}%"></i></span><span>{sc.count(s)}件</span></div>'
        for s in (5, 4, 3, 2, 1))
    body = "\n".join(POST.format(
        st=stars(P[k][3]), ttl=html.escape(P[k][4]), txt=html.escape(P[k][5]), who=html.escape(P[k][1]),
        age=P[k][2], t=P[k][0], like=P[k][6], buy='<span class="buy">ストアで予約した方</span>' if P[k][7] else "")
        for k in ps)
    Path(f"koe/states/{n}.html").write_text(TPL.format(
        svg=BLANKET_SVG, stars=stars(avg), avg=f"{avg:.1f}", n=len(ids), bars=bars, posts=body, at=at), encoding="utf-8")
Path("koe/index.html").write_text(Path("koe/states/0.html").read_text(encoding="utf-8"), encoding="utf-8")
print("ok")
