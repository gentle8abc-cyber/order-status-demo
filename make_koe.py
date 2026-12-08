"""番組用の再現ページ 第3（架空の会社の新商品への口コミ）を、時刻ごとの固定ページ7枚にする。JavaScript は使わない。
答え：1時台から「値上げ」の誤解（税抜 9,800円 と 税込 10,780円 の取りちがえ。前の型も同じ値段）が広がる。
2時台に出た強い批判1件は、3時台のページでは消えている。朝いちばんにやる事＝値段の書き方を直す・お知らせを出す。"""
from pathlib import Path
import html

# (書いた時刻, だれ, 中身, いいね)
P = {
 "g1": ("12/08 22:02", "利用者A", "新しい電気毛布、薄くて軽いのがいい。去年のは重かった。", 12),
 "g2": ("12/08 22:10", "利用者B", "洗濯機で丸洗いできるのは助かる。", 8),
 "g3": ("12/08 22:31", "利用者C", "色が3つから選べるのがうれしい。グレーにする。", 5),
 "g4": ("12/08 23:05", "利用者D", "タイマーが1時間単位になったのが地味にうれしい。", 9),
 "g5": ("12/08 23:12", "利用者E", "親にプレゼントしようかな。", 4),
 "g6": ("12/08 23:28", "利用者F", "電気代の目安が書いてあって親切。", 6),
 "g7": ("12/08 23:39", "利用者G", "予約しました。届くのが楽しみ。", 3),
 "m1": ("12/09 00:22", "利用者H", "10,780円って高すぎない？前の型は9,800円だったのに、1,000円近く値上げ？", 15),
 "g8": ("12/09 00:30", "利用者I", "肌ざわりの説明がくわしくて分かりやすい。", 2),
 "g9": ("12/09 00:37", "利用者J", "ダブルの大きさも出してほしい。", 3),
 "x1": ("12/09 01:18", "利用者K", "値上げをこっそり隠している。この会社の物はもう買わない。", 21),
 "m2": ("12/09 01:33", "利用者L", "え、値上げしたの？知らなかった。", 7),
 "m3": ("12/09 02:05", "利用者M", "値上げらしいから、前の型を探してくる。", 11),
 "m4": ("12/09 02:21", "利用者N", "1,000円の値上げはきつい。", 9),
 "m5": ("12/09 02:36", "利用者O", "値上げの説明が無いのは不親切だと思う。", 13),
 "m6": ("12/09 03:02", "利用者P", "値上げなら買うのやめようかな。", 6),
 "c1": ("12/09 03:27", "利用者Q", "上の商品の説明を見ると、本体9,800円（税抜）で、税込だと10,780円。前の型も同じ9,800円（税抜）なので、値上げではないのでは？", 4),
 "m7": ("12/09 03:35", "利用者R", "値上げの話、本当？", 2),
 "g10": ("12/09 04:12", "利用者S", "寒くなってきたので、ちょうどいい時期の発売。", 3),
}
# 状態ごとに、見えている投稿（新しい順に並べる）。x1 は 2:45 の状態にだけ出て、3:45 で消える。
STATES = [
 ("0", "12/08 22:00", ["g1", "g2", "g3"]),
 ("1", "12/08 23:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7"]),
 ("2", "12/09 00:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9"]),
 ("3", "12/09 01:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "x1", "m2"]),
 ("4", "12/09 02:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "x1", "m2", "m3", "m4", "m5"]),
 ("5", "12/09 03:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "m2", "m3", "m4", "m5", "m6", "c1", "m7"]),
 ("6", "12/09 04:45", ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "m1", "g8", "g9", "m2", "m3", "m4", "m5", "m6", "c1", "m7", "g10"]),
]
TPL = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>みんなの声：ぬくもり毛布 NK-2（番組用の再現）</title>
<style>
body{{font-family:"Hiragino Sans","Yu Gothic UI",sans-serif;background:#f3f4f1;color:#222;margin:0}}
.demo{{background:#e6efe3;color:#2b3a28;text-align:center;font-size:14px;padding:8px}}
.wrap{{max-width:600px;margin:20px auto;padding:0 14px}}
.prod{{background:#fff;border:1px solid #e0e2dc;border-radius:12px;padding:18px 22px;margin-bottom:16px}}
h1{{font-size:20px;margin:0 0 6px}}
.prod p{{margin:4px 0;font-size:15px;line-height:1.6}}
.meta{{color:#555;font-size:14px;margin:0 0 10px}}
.post{{background:#fff;border:1px solid #e0e2dc;border-radius:10px;padding:12px 16px;margin-bottom:10px}}
.who{{color:#555;font-size:13px}}
.txt{{font-size:16px;margin:6px 0;line-height:1.6}}
.like{{color:#777;font-size:13px}}
</style>
</head>
<body>
<div class="demo">番組用の再現です。実在の会社・商品・投稿ではありません。</div>
<div class="wrap">
<div class="prod">
<h1>ぬくもり毛布 NK-2（まるまる電機・架空の会社）</h1>
<p>12月8日 22時に発表した新しい電気毛布です。</p>
<p>値段：本体 9,800円（税抜）／税込 10,780円</p>
<p>前の型 NK-1 の値段：本体 9,800円（税抜）／税込 10,780円</p>
</div>
<div class="meta">みんなの声 {n}件（新しい順）／最後に更新 {at}（日本時間）</div>
{posts}
</div>
</body>
</html>
"""
POST = '<div class="post"><div class="who">{who}・{t}</div><div class="txt">{txt}</div><div class="like">いいね {like}</div></div>'
Path("koe/states").mkdir(parents=True, exist_ok=True)
for n, at, ids in STATES:
    ps = sorted(ids, key=lambda k: P[k][0], reverse=True)
    body = "\n".join(POST.format(t=P[k][0], who=P[k][1], txt=html.escape(P[k][2]), like=P[k][3]) for k in ps)
    Path(f"koe/states/{n}.html").write_text(TPL.format(n=len(ids), at=at, posts=body), encoding="utf-8")
Path("koe/index.html").write_text(Path("koe/states/0.html").read_text(encoding="utf-8"), encoding="utf-8")
print("ok")
