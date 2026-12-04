# SPDX-License-Identifier: AGPL-3.0-only
# Colab hosting adapter, 2026-12-04. Original UI/calculation cells retained below.
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
os.environ.setdefault('GRADIO_ANALYTICS_ENABLED', 'False')
os.environ.setdefault('MPLBACKEND', 'Agg')
NATAL_COVER_PATH = BASE_DIR / 'natal.png'
# === Original notebook cell 1 ===
# Dependencies are installed by requirements.txt before startup.


# === Original notebook cell 2 ===

#@title 基本設定

import swisseph as swe
import matplotlib.pyplot as plt
import numpy as np

from datetime import datetime, timedelta
from itertools import combinations
from matplotlib.transforms import Bbox
from IPython.display import HTML, display

# natalの基本配色
BG = "#EAE3D8"
IVORY = "#F7F4EE"
NAVY = "#48566B"
GOLD = "#B49A40"
RED = "#B06E69"
TEXT = "#302E2B"

# 10天体
planets = {
    "太陽": swe.SUN,
    "月": swe.MOON,
    "水星": swe.MERCURY,
    "金星": swe.VENUS,
    "火星": swe.MARS,
    "木星": swe.JUPITER,
    "土星": swe.SATURN,
    "天王星": swe.URANUS,
    "海王星": swe.NEPTUNE,
    "冥王星": swe.PLUTO
}

# 天体マーク
symbols = {
    "太陽": "☉",
    "月": "☾",
    "水星": "☿",
    "金星": "♀",
    "火星": "♂",
    "木星": "♃",
    "土星": "♄",
    "天王星": "♅",
    "海王星": "♆",
    "冥王星": "♇"
}

# 12星座
signs = [
    "牡羊座", "牡牛座", "双子座",
    "蟹座", "獅子座", "乙女座",
    "天秤座", "蠍座", "射手座",
    "山羊座", "水瓶座", "魚座"
]

# アスペクトの設定
aspects = {
    0: NAVY,
    60: NAVY,
    90: RED,
    120: NAVY,
    180: RED
}

# 許容角度（仮設定）
orb = {
    0: 8,
    60: 5,
    90: 6,
    120: 6,
    180: 8
}

# 47都道府県の代表座標
prefecture_data = {
    "北海道": (43.064310, 141.346879),
    "青森県": (40.824589, 140.740548),
    "岩手県": (39.703526, 141.152696),
    "宮城県": (38.268579, 140.872072),
    "秋田県": (39.718626, 140.102381),
    "山形県": (38.240434, 140.363690),
    "福島県": (37.750029, 140.467771),
    "茨城県": (36.341737, 140.446824),
    "栃木県": (36.565912, 139.883592),
    "群馬県": (36.390688, 139.060453),
    "埼玉県": (35.857033, 139.649012),
    "千葉県": (35.604560, 140.123154),
    "東京都": (35.689501, 139.691722),
    "神奈川県": (35.447734, 139.642537),
    "新潟県": (37.902451, 139.023245),
    "富山県": (36.695265, 137.211305),
    "石川県": (36.594606, 136.625669),
    "福井県": (36.065209, 136.221720),
    "山梨県": (35.664108, 138.568455),
    "長野県": (36.651306, 138.180904),
    "岐阜県": (35.391174, 136.723657),
    "静岡県": (34.976944, 138.383056),
    "愛知県": (35.180209, 136.906582),
    "三重県": (34.730278, 136.508611),
    "滋賀県": (35.004513, 135.868568),
    "京都府": (35.021242, 135.755613),
    "大阪府": (34.686344, 135.520037),
    "兵庫県": (34.691257, 135.183078),
    "奈良県": (34.685274, 135.832861),
    "和歌山県": (34.226111, 135.167500),
    "鳥取県": (35.503449, 134.238261),
    "島根県": (35.472293, 133.050520),
    "岡山県": (34.661739, 133.935032),
    "広島県": (34.396558, 132.459646),
    "山口県": (34.186041, 131.470654),
    "徳島県": (34.065761, 134.559286),
    "香川県": (34.340112, 134.043291),
    "愛媛県": (33.841642, 132.765682),
    "高知県": (33.559722, 133.531111),
    "福岡県": (33.606389, 130.417968),
    "佐賀県": (33.249351, 130.298792),
    "長崎県": (32.750040, 129.867251),
    "熊本県": (32.789800, 130.741584),
    "大分県": (33.238130, 131.612645),
    "宮崎県": (31.911034, 131.423887),
    "鹿児島県": (31.560171, 130.558025),
    "沖縄県": (26.212445, 127.680922)
}

# 基本設定の確認
assert len(planets) == 10
assert len(symbols) == 10
assert set(planets) == set(symbols)
assert len(signs) == 12
assert len(prefecture_data) == 47

print("natal 基本設定")
print("登録天体数：", len(planets))
print("登録星座数：", len(signs))
print("登録都道府県数：", len(prefecture_data))
print("基本設定：正常")


# === Original notebook cell 3 ===

#@title 出生データの入力

year = 2000 #@param {type:"integer"}
month = 1 #@param {type:"integer"}
day = 1 #@param {type:"integer"}

hour = 12 #@param {type:"integer"}
minute = 0 #@param {type:"integer"}

time_unknown = True #@param {type:"boolean"}

prefecture = "東京都" #@param ["北海道","青森県","岩手県","宮城県","秋田県","山形県","福島県","茨城県","栃木県","群馬県","埼玉県","千葉県","東京都","神奈川県","新潟県","富山県","石川県","福井県","山梨県","長野県","岐阜県","静岡県","愛知県","三重県","滋賀県","京都府","大阪府","兵庫県","奈良県","和歌山県","鳥取県","島根県","岡山県","広島県","山口県","徳島県","香川県","愛媛県","高知県","福岡県","佐賀県","長崎県","熊本県","大分県","宮崎県","鹿児島県","沖縄県"]

# 入力内容の確認
input_valid = False

try:

    # 時刻不明の場合は正午を使用
    calc_hour = 12 if time_unknown else hour
    calc_minute = 0 if time_unknown else minute

    birth = datetime(
        year, month, day,
        calc_hour, calc_minute
    )

    latitude, longitude = prefecture_data[prefecture]

    input_valid = True

    print("生年月日：" + birth.strftime("%Y年%m月%d日"))

    print("出生時刻：" + (
        "不明（12:00を基準に計算）"
        if time_unknown
        else birth.strftime("%H:%M")
    ))

    print("出生地：" + prefecture)
    print("入力内容：正常")

except (ValueError, KeyError):

    print("入力内容に誤りがあります。")
    print("生年月日・出生時刻・出生地を確認してください。")


# === Original notebook cell 4 ===

#@title ホロスコープの計算

# 入力内容の確認
if not input_valid:
    raise ValueError("出生データの入力内容を確認してください。")

# 日本時間から世界標準時に変換
utc = birth - timedelta(hours=9)

jd = swe.julday(
    utc.year,
    utc.month,
    utc.day,
    utc.hour + utc.minute / 60
)

# 10天体の位置計算
planet_positions = {}

for name, planet in planets.items():

    result, flags = swe.calc_ut(
        jd, planet, swe.FLG_MOSEPH
    )

    planet_positions[name] = result[0] % 360

# 12ハウス・ASC・MCの計算
cusps, ascmc = swe.houses(
    jd, latitude, longitude, b'P'
)

asc = ascmc[0]
mc = ascmc[1]

# アスペクトの計算
aspect_results = []

for (name1, degree1), (name2, degree2) in combinations(
    planet_positions.items(), 2
):

    angle = abs(degree1 - degree2)
    angle = min(angle, 360 - angle)

    for aspect, color in aspects.items():

      if abs(angle - aspect) <= orb[aspect]:

            aspect_results.append({
                "天体1": name1,
                "天体2": name2,
                "角度": aspect,
                "実際の角度": angle,
                "誤差": abs(angle - aspect),
                "色": color
            })

            break

# 月星座の候補
moon_signs = []

if time_unknown:

    start_utc = datetime(
        year, month, day
    ) - timedelta(hours=9)

    # 当日の月星座を1分間隔で確認
    for m in range(1440):

        t = start_utc + timedelta(minutes=m)

        check_jd = swe.julday(
            t.year, t.month, t.day,
            t.hour + t.minute / 60
        )

        result, flags = swe.calc_ut(
            check_jd, swe.MOON, swe.FLG_MOSEPH
        )

        degree = result[0] % 360
        sign = signs[int(degree // 30)]

        if sign not in moon_signs:
            moon_signs.append(sign)

else:

    moon_degree = planet_positions["月"]
    moon_signs = [
        signs[int(moon_degree // 30)]
    ]

# 計算結果の確認
assert len(planet_positions) == 10
assert len(cusps) == 12

print("天体の計算結果")
print("------------------------")

for name, degree in planet_positions.items():

    sign = signs[int(degree // 30)]

    print(f"{name}：{sign} {degree % 30:.1f}°")

print("------------------------")
print("計算天体数：", len(planet_positions))
print("計算ハウス数：", len(cusps))
print("アスペクト数：", len(aspect_results))
print("月星座：" + "・".join(moon_signs))

if time_unknown:
    print("出生時刻不明：12:00を基準に計算")
    print("ハウス・ASC・MCなどは参考値です。")

print("ホロスコープの計算：正常")


# === Original notebook cell 5 ===

#@title ホロスコープの描画

# ASCを左側に固定
def position(degree, radius):

    angle = np.radians(180 + degree - asc)

    return (
        radius * np.cos(angle),
        radius * np.sin(angle)
    )

# 台紙の作成
fig, ax = plt.subplots(figsize=(7, 7))

fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

# 台紙の3つの円
for radius in [1.0, 0.85, 0.48]:

    ax.add_patch(plt.Circle(
        (0, 0), radius,
        fill=False,
        color=NAVY,
        linewidth=0.7
    ))

# ハウス番号と区切り線
for i in range(12):

    start = cusps[i]
    end = cusps[(i + 1) % 12]

    width = (end - start) % 360
    middle = (start + width / 2) % 360

    x1, y1 = position(start, 0.48)
    x2, y2 = position(start, 1.0)

    ax.plot(
        [x1, x2], [y1, y2],
        color=NAVY,
        linewidth=0.7
    )

    x, y = position(middle, 0.925)

    ax.text(
        x, y, str(i + 1),
        ha="center",
        va="center",
        fontsize=12,
        color=NAVY
    )

# ASC・MCの目印
for degree in [
    asc, mc,
    asc + 180, mc + 180
]:

    x1, y1 = position(degree, 1.0)
    x2, y2 = position(degree, 1.05)

    ax.plot(
        [x1, x2], [y1, y2],
        color=NAVY,
        linewidth=1.2
    )

# アスペクト線
for item in aspect_results:

    degree1 = planet_positions[item["天体1"]]
    degree2 = planet_positions[item["天体2"]]

    x1, y1 = position(degree1, 0.48)
    x2, y2 = position(degree2, 0.48)

    ax.plot(
        [x1, x2], [y1, y2],
        color=item["色"],
        linewidth=0.8,
        alpha=0.65,
        zorder=1
    )

# 天体マークの作成
planet_artists = {}

for name, degree in planet_positions.items():

    x, y = position(degree, 0.67)

    artist = ax.text(
        x, y, symbols[name],
        fontsize=30 if name in ["太陽", "月"] else 23,
        color=GOLD if name in ["太陽", "月"] else NAVY,
        ha="center",
        va="center",
        fontfamily="DejaVu Sans",
        bbox={
            "facecolor": BG,
            "edgecolor": "none",
            "boxstyle": "square,pad=-0.15"
        },
        zorder=5
    )

    planet_artists[name] = artist

# 描画範囲の確定
ax.set_xlim(-1.1, 1.1)
ax.set_ylim(-1.1, 1.1)
ax.set_aspect("equal")
ax.axis("off")

plt.tight_layout()

fig.canvas.draw()
renderer = fig.canvas.get_renderer()

# 天体マークの重なり防止
placed_boxes = []
unresolved = []

radii = [
    0.67, 0.55, 0.78,
    0.61, 0.73, 0.52, 0.81
]

for name, degree in planet_positions.items():

    artist = planet_artists[name]
    found = False

    for radius in radii:

        x, y = position(degree, radius)

        artist.set_position((x, y))

        bbox = artist.get_window_extent(renderer)

        bbox = Bbox.from_extents(
            bbox.x0 - 2,
            bbox.y0 - 2,
            bbox.x1 + 2,
            bbox.y1 + 2
        )

        overlap = any(
            bbox.overlaps(other)
            for other in placed_boxes
        )

        if not overlap:

            placed_boxes.append(bbox)
            found = True
            break

    if not found:

        unresolved.append(name)
        placed_boxes.append(bbox)

# 出生情報
print("生年月日：" + birth.strftime("%Y年%m月%d日"))

print("出生時刻：" + (
    "不明（12:00を基準に計算）"
    if time_unknown
    else birth.strftime("%H:%M")
))

print("出生地：" + prefecture)

# ホロスコープの表示
plt.show()

# 時刻不明の場合の注意書き
if time_unknown:

    print("出生時刻が不明のため、12:00を基準に作成しています。")
    print("天体の位置・アスペクト・ハウス・ASC・MCは参考値です。")

    if len(moon_signs) > 1:

        print("月星座の候補：" + "・".join(moon_signs))
        print("出生時刻によって月星座が異なります。")

# 重なり防止の確認
if unresolved:

    print("配置調整が必要：" + "・".join(unresolved))

else:

    print("天体マークの重なり：なし")


# === Original notebook cell 6 ===

#@title ホロスコープの詳細情報

# 月星座の候補確認
moon_uncertain = time_unknown and len(moon_signs) > 1

# 共通の表デザイン
table_style = """
    width:100%;
    border-collapse:collapse;
    font-size:14px;
    text-align:center;
"""

# 簡易一覧
html = f"""
<div style="
    background-color:{BG};
    color:{TEXT};
    padding:24px;
    max-width:600px;
">

<div style="
    display:grid;
    grid-template-columns:repeat(5,1fr);
    gap:24px 8px;
    text-align:center;
">
"""

for name, degree in planet_positions.items():

    sign = signs[int(degree // 30)]

    if name == "月" and moon_uncertain:
        sign = "<br>・".join(moon_signs) + " ※"

    color = GOLD if name in ["太陽", "月"] else NAVY
    size = 36 if name in ["太陽", "月"] else 30

    html += f"""
    <div>
        <div style="
            color:{color};
            font-size:{size}px;
            height:48px;
            line-height:48px;
        ">{symbols[name]}</div>

        <div style="font-size:13px;">
            {sign}
        </div>
    </div>
    """

html += "</div>"

# 月星座の注意書き
if moon_uncertain:

    html += f"""
    <p style="
        color:{NAVY};
        font-size:12px;
        margin-top:20px;
    ">
        ※ 出生時刻によって月星座が異なります。
    </p>
    """

# 天体マークについて
html += f"""
<details style="
    margin-top:20px;
    font-size:12px;
    color:{NAVY};
">
    <summary style="
        text-align:right;
        cursor:pointer;
    ">天体マークについて</summary>

    <div style="
        background-color:{IVORY};
        padding:16px;
        margin-top:12px;
        display:grid;
        grid-template-columns:repeat(5,1fr);
        gap:16px 8px;
        text-align:center;
    ">
"""

for name, symbol in symbols.items():

    color = GOLD if name in ["太陽", "月"] else NAVY

    html += f"""
    <div>
        <div style="
            font-size:28px;
            color:{color};
        ">{symbol}</div>

        <div style="color:{TEXT};">
            {name}
        </div>
    </div>
    """

html += """
    </div>

    <p>
        各天体の下に表示されている星座は、
        生まれたときにその天体が位置していた星座です。
    </p>
</details>
"""

# 詳しく見る
html += f"""
<details style="margin-top:24px;">

    <summary style="
        border:1px solid {NAVY};
        padding:12px;
        text-align:center;
        cursor:pointer;
        font-size:14px;
        list-style:none;
    ">詳しく見る</summary>

    <div style="margin-top:24px;">
"""

# 時刻不明の場合の注意書き
if time_unknown:

    html += f"""
    <p style="
        font-size:12px;
        color:{NAVY};
        line-height:1.8;
    ">
        出生時刻が不明のため、
        12:00を基準に計算しています。<br>
        天体の位置・度数・ハウス・ASC・MCは参考値です。
    </p>
    """

# 天体の詳細表
html += f"""
<p>天体の詳細</p>

<table style="{table_style}">
<tr style="border-bottom:1px solid #BEB6AA;">
    <th style="padding:12px;">天体</th>
    <th>星座</th>
    <th>度数</th>
</tr>
"""

for name, degree in planet_positions.items():

    sign = signs[int(degree // 30)]
    color = GOLD if name in ["太陽", "月"] else NAVY

    html += f"""
    <tr style="border-bottom:1px solid #C9C0B4;">
        <td style="padding:12px;text-align:left;">
            <span style="
                color:{color};
                font-size:23px;
                display:inline-block;
                width:35px;
                text-align:center;
            ">{symbols[name]}</span>
            {name}
        </td>
        <td>{sign}</td>
        <td>{degree % 30:.1f}°</td>
    </tr>
    """

html += "</table>"

# ハウスの詳細表
html += f"""
<p style="margin-top:32px;">ハウスの詳細</p>

<table style="{table_style}">
<tr style="border-bottom:1px solid #BEB6AA;">
    <th style="padding:12px;">ハウス</th>
    <th>星座</th>
    <th>度数</th>
</tr>
"""

for i, cusp in enumerate(cusps, 1):

    degree = cusp % 360
    sign = signs[int(degree // 30)]

    html += f"""
    <tr style="border-bottom:1px solid #C9C0B4;">
        <td style="padding:12px;">{i}</td>
        <td>{sign}</td>
        <td>{degree % 30:.1f}°</td>
    </tr>
    """

html += "</table>"

# ASC・MCの詳細表
html += f"""
<p style="margin-top:32px;">ASC・MCの詳細</p>

<table style="{table_style}">
<tr style="border-bottom:1px solid #BEB6AA;">
    <th style="padding:12px;">項目</th>
    <th>星座</th>
    <th>度数</th>
</tr>
"""

for name, degree in [
    ("ASC", asc),
    ("MC", mc)
]:

    degree = degree % 360
    sign = signs[int(degree // 30)]

    html += f"""
    <tr style="border-bottom:1px solid #C9C0B4;">
        <td style="padding:12px;">{name}</td>
        <td>{sign}</td>
        <td>{degree % 30:.1f}°</td>
    </tr>
    """

html += f"""
</table>

<div style="
    font-size:12px;
    line-height:1.8;
    color:{NAVY};
    margin-top:24px;
">
    <p>ASC（アセンダント）<br>
    外見的な印象や自然な振る舞いを表します。</p>

    <p>MC（ミディアム・コエリ）<br>
    社会的な役割や人生で目指す方向性を表します。</p>
</div>

</div>
</details>
</div>
"""

display(HTML(html))


# === Original notebook cell 7 ===

#@title 占い結果の作成

from collections import Counter
from html import escape

# 12星座の特徴
sign_traits = {
    "牡羊座": "自分から行動を起こし、新しいことに挑戦する",
    "牡牛座": "安定を大切にし、着実に物事を積み重ねる",
    "双子座": "好奇心を持ち、柔軟に情報を取り入れる",
    "蟹座": "身近な人を大切にし、安心できる関係を育てる",
    "獅子座": "自分らしさを表現し、創造性を発揮する",
    "乙女座": "細かな部分に気づき、物事を丁寧に整える",
    "天秤座": "周囲との調和を考え、バランスを取る",
    "蠍座": "物事を深く掘り下げ、強い信念を持つ",
    "射手座": "自由を求め、新しい知識や経験を楽しむ",
    "山羊座": "目標を定め、責任を持って努力を続ける",
    "水瓶座": "独自の視点を持ち、既存の枠にとらわれず考える",
    "魚座": "豊かな感受性を持ち、人の気持ちに寄り添う"
}

# 天体が表すテーマ
planet_themes = {
    "太陽": "自己表現",
    "月": "感情や安心感",
    "水星": "思考やコミュニケーション",
    "金星": "愛情や美的感覚",
    "火星": "行動力や情熱",
    "木星": "成長や可能性",
    "土星": "責任感や継続力",
    "天王星": "独創性や変化",
    "海王星": "想像力や感受性",
    "冥王星": "深い探究や変革"
}

# 天体の星座
planet_signs = {
    name: signs[int(degree // 30)]
    for name, degree in planet_positions.items()
}

# 4元素・3区分・2区分
elements = ["火", "土", "風", "水"]
modalities = ["活動宮", "不動宮", "柔軟宮"]

element_counts = Counter()
modality_counts = Counter()
polarity_counts = Counter()

# 時刻不明で星座が変わる天体を除外
uncertain_planets = set()

if time_unknown:

    start = datetime(year, month, day) - timedelta(hours=9)

    for name, planet in planets.items():

        candidates = set()

        for m in range(1440):

            t = start + timedelta(minutes=m)

            check_jd = swe.julday(
                t.year, t.month, t.day,
                t.hour + t.minute / 60
            )

            result, flags = swe.calc_ut(
                check_jd, planet, swe.FLG_MOSEPH
            )

            candidates.add(
                int((result[0] % 360) // 30)
            )

        if len(candidates) > 1:
            uncertain_planets.add(name)

for name, degree in planet_positions.items():

    if name in uncertain_planets:
        continue

    index = int(degree // 30)

    element_counts[elements[index % 4]] += 1
    modality_counts[modalities[index % 3]] += 1

    polarity = "男性宮" if index % 2 == 0 else "女性宮"

    polarity_counts[polarity] += 1

# 天体のハウスを判定
planet_houses = {}

if not time_unknown:

    for name, degree in planet_positions.items():

        for i in range(12):

            start = cusps[i]
            end = cusps[(i + 1) % 12]

            width = (end - start) % 360
            offset = (degree - start) % 360

            if offset < width:
                planet_houses[name] = i + 1
                break

# 星座から文章を取得
def trait(name):

    if name in uncertain_planets:
        return None

    return sign_traits[planet_signs[name]]

# 占い文章を組み立てる
def describe(name, prefix):

    value = trait(name)

    if value is None:
        return ""

    return f"{prefix}には、{value}傾向が表れそうです。"

# ハウスによる補足
def house_note(numbers, theme):

    if time_unknown:
        return ""

    members = [
        name for name, house in planet_houses.items()
        if house in numbers
    ]

    if not members:
        return ""

    themes = "・".join(
        planet_themes[name] for name in members
    )

    return (
        f"{theme}では、{themes}が"
        "自分らしさを発揮する手がかりになりそうです。"
    )

# 元素の特徴
element_traits = {
    "火": "情熱や行動力",
    "土": "現実性や安定感",
    "風": "知性や柔軟な交流",
    "水": "感受性や共感力"
}

element_text = ""

if element_counts:

    highest = max(element_counts.values())

    dominant = [
        e for e in elements
        if element_counts[e] == highest
    ]

    element_text = (
        "全体として、"
        + "・".join(element_traits[e] for e in dominant)
        + "が特徴として表れやすい配置です。"
    )

# アスペクトによる補足
# 時刻不明の場合は判定に使用しない
def aspect_note(angles, target_planets):

    if time_unknown:
        return ""

    matches = [
        item for item in aspect_results
        if item["角度"] in angles
        and (
            item["天体1"] in target_planets
            or item["天体2"] in target_planets
        )
    ]

    if not matches:
        return ""

    matches.sort(key=lambda item: item["誤差"])

    item = matches[0]

    a = planet_themes[item["天体1"]]
    b = planet_themes[item["天体2"]]

    if item["角度"] in [60, 120]:

        return (
            f"{a}と{b}を組み合わせることで、"
            "持ち味を自然に発揮できそうです。"
        )

    return (
        f"{a}と{b}のバランスを意識することが、"
        "成長への手がかりになりそうです。"
    )

# ASC・MCの解釈
asc_text = ""
mc_text = ""

if not time_unknown:

    asc_sign = signs[int((asc % 360) // 30)]
    mc_sign = signs[int((mc % 360) // 30)]

    asc_text = (
        "周囲からは、"
        + sign_traits[asc_sign]
        + "人という印象を持たれやすいかもしれません。"
    )

    mc_text = (
        "社会の中では、"
        + sign_traits[mc_sign]
        + "姿勢が一つの方向性になりそうです。"
    )

# 占い結果7項目
readings = {

    "基本性格":
        describe("太陽", "自分らしい生き方")
        + describe("月", "心の内側")
        + asc_text
        + element_text,

    "恋愛傾向":
        describe("金星", "愛情の表現")
        + describe("火星", "恋愛での行動")
        + describe("月", "安心できる関係")
        + house_note([5, 7], "恋愛やパートナーシップ"),

    "仕事・適性":
        describe("太陽", "仕事への向き合い方")
        + describe("水星", "考え方や判断")
        + describe("土星", "責任のある場面")
        + mc_text
        + house_note([6, 10], "仕事や社会生活"),

    "人間関係":
        describe("水星", "人との会話")
        + describe("金星", "人との距離感")
        + describe("月", "親しい関係")
        + house_note([7, 11], "人とのつながり"),

    "自分の強み":
        describe("太陽", "自分の持ち味")
        + describe("木星", "可能性を広げる場面")
        + aspect_note([60, 120], ["太陽", "木星"])
        + "自分に合った方法を見つけることで、"
          "こうした持ち味を活かせそうです。",

    "苦手なこと・課題":
        describe("土星", "課題に向き合う姿勢")
        + aspect_note([90, 180], list(planets.keys()))
        + "自分のペースを大切にしながら、"
          "考え方や行動に余裕を持つことが成長につながりそうです。",

    "才能・可能性":
        describe("木星", "成長の方向性")
        + describe("水星", "知識や表現")
        + describe("天王星", "新しい発想")
        + describe("海王星", "想像力")
        + describe("冥王星", "深く取り組む力")
}

# 結果の表示
html = f"""
<div style="
    background-color:{BG};
    color:{TEXT};
    padding:24px;
    max-width:600px;
">
"""

for title, reading in readings.items():

    html += f"""
    <details style="
        border-bottom:1px solid #C9C0B4;
        padding:16px 0;
    ">
        <summary style="
            font-size:16px;
            cursor:pointer;
        ">{escape(title)}</summary>

        <p style="
            font-size:14px;
            line-height:2;
            margin:16px 0;
        ">{escape(reading)}</p>
    </details>
    """

if time_unknown:

    html += f"""
    <p style="
        font-size:12px;
        color:{NAVY};
        line-height:1.8;
    ">
        出生時刻が不明のため、ハウス・ASC・MC・
        アスペクトおよび当日中に星座が変わる天体は、
        占い結果の判定から除外しています。
    </p>
    """

html += f"""
<p style="
    font-size:11px;
    color:{NAVY};
    margin-top:24px;
    line-height:1.8;
">
    この結果は西洋占星術に基づく解釈であり、
    科学的な性格診断ではありません。
</p>
</div>
"""

display(HTML(html))


# === Original notebook cell 8 ===
#@title Webアプリの実行環境

# Installed during build.

import gradio as gr

print("Gradioバージョン：" + gr.__version__)
print("Webアプリの実行環境：準備完了")

# === Original notebook cell 9 ===
# Cover image ships with the deployment; no Drive account access is needed.
if not NATAL_COVER_PATH.is_file():
    raise FileNotFoundError('natal.png is missing from the deployment')


# === Original notebook cell 10 ===

#@title natal Webアプリ

import gradio as gr
import base64
import calendar
import io
import os
from collections import Counter
from html import escape
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg

# 表紙イラスト
with open(NATAL_COVER_PATH, "rb") as f:
    cover_image = base64.b64encode(f.read()).decode()

# 共通デザイン
css = """
.gradio-container {
    background: #EAE3D8 !important;
    color: #302E2B !important;
    max-width: 520px !important;
    margin: auto !important;
    font-family: "Noto Sans JP", sans-serif !important;
}
.gradio-container .block,
.gradio-container .form {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}
.natal-title {
    text-align: center;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 52px;
    font-weight: 400;
    line-height: 1.1;
    color: #302E2B;
}
.natal-subtitle {
    text-align: center;
    font-size: 10px;
    letter-spacing: 4px;
    color: #48566B;
}
.natal-button {
    background: transparent !important;
    border: 1px solid #48566B !important;
    border-radius: 0 !important;
    color: #302E2B !important;
    font-weight: normal !important;
    box-shadow: none !important;
}
.gradio-container input,
.gradio-container select {
    background: #F7F4EE !important;
    color: #302E2B !important;
}
footer {
    display: none !important;
}
"""

# ヘッダー
def header(subtitle):

    return f"""
    <div style="padding:20px 0;text-align:center;">
        <div class="natal-title">natal</div>
        <div class="natal-subtitle">{subtitle}</div>
    </div>
    """

# 表の作成
def make_table(headers, rows):

    html = """
    <table style="
        width:100%;
        border-collapse:collapse;
        font-size:13px;
        text-align:center;
        color:#302E2B;
    ">
    <tr>
    """

    for h in headers:
        html += f"""
        <th style="padding:10px;
        border-bottom:1px solid #BEB6AA;">{h}</th>
        """

    html += "</tr>"

    for row in rows:

        html += "<tr>"

        for value in row:
            html += f"""
            <td style="padding:10px 4px;
            border-bottom:1px solid #C9C0B4;">
            {value}</td>
            """

        html += "</tr>"

    return html + "</table>"

# 天体記号の表示
def mark(name, size=28):

    color = GOLD if name in ["太陽", "月"] else NAVY

    return f"""
    <span style="color:{color};
    font-size:{size}px;">{symbols[name]}</span>
    """

# Webアプリ用の計算処理
def calculate_natal(y, m, d, h, mi, unknown, place):

    try:

        y, m, d = int(y), int(m), int(d)
        h = 12 if unknown else int(h)
        mi = 0 if unknown else int(mi)

        local_birth = datetime(y, m, d, h, mi)

        if local_birth.date() > datetime.now().date():
            raise ValueError()

        lat, lon = prefecture_data[place]

    except (ValueError, TypeError, KeyError):

        raise gr.Error("生年月日・出生時刻・出生地を確認してください。")

    utc_birth = local_birth - timedelta(hours=9)

    julian = swe.julday(
        utc_birth.year,
        utc_birth.month,
        utc_birth.day,
        utc_birth.hour + utc_birth.minute / 60
    )

    positions = {
        name: swe.calc_ut(
            julian, planet, swe.FLG_MOSEPH
        )[0][0] % 360
        for name, planet in planets.items()
    }

    house_cusps, angles = swe.houses(
        julian, lat, lon, b"P"
    )

    local_asc, local_mc = angles[0], angles[1]

    local_aspects = []

    for (a, da), (b, db) in combinations(
        positions.items(), 2
    ):

        angle = abs(da - db)
        angle = min(angle, 360 - angle)

        for aspect, color in aspects.items():

            if abs(angle - aspect) <= orb[aspect]:

                local_aspects.append({
                    "天体1": a,
                    "天体2": b,
                    "角度": aspect,
                    "誤差": abs(angle - aspect),
                    "色": color
                })

                break

    # 時刻不明の場合の星座候補
    candidates = {}

    for name, planet in planets.items():

        if not unknown:

            candidates[name] = [
                signs[int(positions[name] // 30)]
            ]

            continue

        found = []

        start = datetime(y, m, d) - timedelta(hours=9)

        for minute_index in range(1440):

            t = start + timedelta(minutes=minute_index)

            check_jd = swe.julday(
                t.year, t.month, t.day,
                t.hour + t.minute / 60
            )

            degree = swe.calc_ut(
                check_jd, planet, swe.FLG_MOSEPH
            )[0][0] % 360

            sign = signs[int(degree // 30)]

            if sign not in found:
                found.append(sign)

        candidates[name] = found

    # ホロスコープの描画
    def xy(degree, radius):

        angle = np.radians(
            180 + degree - local_asc
        )

        return (
            radius * np.cos(angle),
            radius * np.sin(angle)
        )

    fig = Figure(figsize=(6, 6), facecolor=BG)
    canvas = FigureCanvasAgg(fig)
    ax = fig.add_subplot(111)
    ax.set_facecolor(BG)

    for radius in [1.0, 0.85, 0.48]:

        ax.add_patch(plt.Circle(
            (0, 0), radius,
            fill=False,
            color=NAVY,
            linewidth=0.7
        ))

    for i in range(12):

        start = house_cusps[i]
        end = house_cusps[(i + 1) % 12]

        width = (end - start) % 360

        x1, y1 = xy(start, 0.48)
        x2, y2 = xy(start, 1.0)

        ax.plot(
            [x1, x2], [y1, y2],
            color=NAVY, linewidth=0.7
        )

        x, y = xy(
            start + width / 2, 0.925
        )

        ax.text(
            x, y, str(i + 1),
            ha="center", va="center",
            fontsize=10, color=NAVY
        )

    for degree in [
        local_asc, local_mc,
        local_asc + 180, local_mc + 180
    ]:

        x1, y1 = xy(degree, 1.0)
        x2, y2 = xy(degree, 1.05)

        ax.plot(
            [x1, x2], [y1, y2],
            color=NAVY, linewidth=1.0
        )

    for item in local_aspects:

        x1, y1 = xy(
            positions[item["天体1"]], 0.48
        )

        x2, y2 = xy(
            positions[item["天体2"]], 0.48
        )

        ax.plot(
            [x1, x2], [y1, y2],
            color=item["色"],
            linewidth=0.8,
            alpha=0.65
        )

    artists = {}

    for name, degree in positions.items():

        x, y = xy(degree, 0.67)

        artists[name] = ax.text(
            x, y, symbols[name],
            fontsize=26 if name in ["太陽", "月"] else 20,
            color=GOLD if name in ["太陽", "月"] else NAVY,
            ha="center",
            va="center",
            fontfamily="DejaVu Sans",
            bbox={
                "facecolor": BG,
                "edgecolor": "none",
                "boxstyle": "square,pad=-0.15"
            },
            zorder=5
        )

    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout(pad=0.3)

    canvas.draw()

    renderer = canvas.get_renderer()
    boxes = []
    unresolved = []

    for name, degree in positions.items():

        artist = artists[name]
        found = False

        for radius in [
            0.67, 0.55, 0.78,
            0.61, 0.73, 0.52, 0.81
        ]:

            artist.set_position(
                xy(degree, radius)
            )

            b = artist.get_window_extent(renderer)

            b = Bbox.from_extents(
                b.x0 - 2, b.y0 - 2,
                b.x1 + 2, b.y1 + 2
            )

            if not any(
                b.overlaps(other)
                for other in boxes
            ):

                boxes.append(b)
                found = True
                break

        if not found:

            unresolved.append(name)
            boxes.append(b)

    buffer = io.BytesIO()

    fig.savefig(
        buffer, format="png",
        dpi=150, facecolor=BG
    )

    chart_image = base64.b64encode(
        buffer.getvalue()
    ).decode()

    chart = f"""
    <img src="data:image/png;base64,{chart_image}"
    style="width:100%;display:block;">
    """

    notice = ""

    if unknown:

        notice = f"""
        <p style="font-size:11px;
        color:{NAVY};line-height:1.8;">
        出生時刻が不明のため、12:00を基準に
        作成しています。天体の位置・アスペクト・
        ハウス・ASC・MCは参考値です。
        </p>
        """

    if unresolved:

        notice += """
        <p style="font-size:11px;">
        一部の天体マークが接近しています。
        詳細表でご確認ください。
        </p>
        """

    # 簡易一覧
    simple = """
    <div style="display:grid;
    grid-template-columns:repeat(5,minmax(0,1fr));
    gap:20px 4px;text-align:center;">
    """

    for name in planets:

        label = "<br>・".join(candidates[name])

        if len(candidates[name]) > 1:
            label += " ※"

        simple += f"""
        <div>
        {mark(name, 34)}
        <div style="font-size:12px;">{label}</div>
        </div>
        """

    simple += "</div>"

    if any(
        len(v) > 1 for v in candidates.values()
    ):

        simple += """
        <p style="font-size:11px;">
        ※ 出生時刻によって星座が異なります。
        </p>
        """

    # 天体マークの説明
    simple += """
    <details style="margin:22px 0;">
    <summary style="font-size:12px;
    text-align:right;cursor:pointer;">
    天体マークについて
    </summary>
    <div style="background:#F7F4EE;
    padding:16px;margin-top:12px;
    display:grid;
    grid-template-columns:repeat(5,1fr);
    gap:16px;text-align:center;">
    """

    for name in planets:

        simple += f"""
        <div>{mark(name)}
        <div style="font-size:11px;">{name}</div>
        </div>
        """

    simple += """
    </div>
    <p style="font-size:11px;">
    各天体の下の星座は、生まれたときに
    その天体が位置していた星座です。
    </p>
    </details>
    """

    # 詳細表
    planet_rows = []

    for name, degree in positions.items():

        planet_rows.append([
            mark(name, 22) + " " + name,
            signs[int(degree // 30)],
            f"{degree % 30:.1f}°"
        ])

    house_rows = [
        [
            i,
            signs[int((degree % 360) // 30)],
            f"{degree % 30:.1f}°"
        ]
        for i, degree in enumerate(house_cusps, 1)
    ]

    angle_rows = [
        [
            name,
            signs[int((degree % 360) // 30)],
            f"{degree % 30:.1f}°"
        ]
        for name, degree in [
            ("ASC", local_asc),
            ("MC", local_mc)
        ]
    ]

    detailed = header("あなたのホロスコープ")
    detailed += chart + notice

    detailed += "<h3>天体の詳細</h3>"

    detailed += make_table(
        ["天体", "星座", "度数"], planet_rows
    )

    detailed += "<h3>ハウスの詳細</h3>"

    detailed += make_table(
        ["ハウス", "星座", "度数"], house_rows
    )

    detailed += "<h3>ASC・MCの詳細</h3>"

    detailed += make_table(
        ["項目", "星座", "度数"], angle_rows
    )

    detailed += """
    <p style="font-size:12px;line-height:1.8;">
    ASC（アセンダント）<br>
    外見的な印象や自然な振る舞いを表します。
    </p>
    <p style="font-size:12px;line-height:1.8;">
    MC（ミディアム・コエリ）<br>
    社会的な役割や人生の方向性を表します。
    </p>
    """

    # 占い結果
    def describe_planet(name, prefix):

        if len(candidates[name]) > 1:
            return ""

        sign = candidates[name][0]

        return (
            prefix + "には、" +
            sign_traits[sign] +
            "傾向が表れそうです。"
        )

    # ハウスの判定
    local_houses = {}

    if not unknown:

        for name, degree in positions.items():

            for i in range(12):

                start = house_cusps[i]
                end = house_cusps[(i+1) % 12]

                if (
                    (degree-start) % 360
                    < (end-start) % 360
                ):

                    local_houses[name] = i + 1
                    break

    def house_text(numbers):

        if unknown:
            return ""

        names = [
            name for name, house
            in local_houses.items()
            if house in numbers
        ]

        if not names:
            return ""

        return (
            "この分野では、" +
            "・".join(
                planet_themes[n] for n in names
            ) +
            "が持ち味を活かす手がかりになりそうです。"
        )

    def aspect_text(angles, targets):

        if unknown:
            return ""

        matches = [
            item for item in local_aspects
            if item["角度"] in angles
            and (
                item["天体1"] in targets
                or item["天体2"] in targets
            )
        ]

        if not matches:
            return ""

        item = min(
            matches, key=lambda v: v["誤差"]
        )

        a = planet_themes[item["天体1"]]
        b = planet_themes[item["天体2"]]

        if item["角度"] in [60, 120]:

            return (
                a + "と" + b +
                "を組み合わせることで、持ち味を発揮できそうです。"
            )

        return (
            a + "と" + b +
            "のバランスを意識することが成長の手がかりになりそうです。"
        )

    # 4元素
    element_names = ["火", "土", "風", "水"]

    counts = Counter(
        element_names[
            signs.index(candidates[name][0]) % 4
        ]
        for name in planets
        if len(candidates[name]) == 1
    )

    element_note = ""

    if counts:

        highest = max(counts.values())

        dominant = [
            element_traits[e]
            for e in element_names
            if counts[e] == highest
        ]

        element_note = (
            "全体として、" +
            "・".join(dominant) +
            "が特徴として表れやすい配置です。"
        )

    asc_note = ""
    mc_note = ""

    if not unknown:

        asc_note = (
            "周囲からは、" +
            sign_traits[
                signs[int(local_asc % 360 // 30)]
            ] +
            "人という印象を持たれやすいかもしれません。"
        )

        mc_note = (
            "社会の中では、" +
            sign_traits[
                signs[int(local_mc % 360 // 30)]
            ] +
            "姿勢が一つの方向性になりそうです。"
        )

    texts = {

        "基本性格":
            describe_planet("太陽", "自分らしい生き方")
            + describe_planet("月", "心の内側")
            + asc_note + element_note,

        "恋愛傾向":
            describe_planet("金星", "愛情の表現")
            + describe_planet("火星", "恋愛での行動")
            + describe_planet("月", "安心できる関係")
            + house_text([5,7]),

        "仕事・適性":
            describe_planet("太陽", "仕事への向き合い方")
            + describe_planet("水星", "考え方や判断")
            + describe_planet("土星", "責任のある場面")
            + mc_note + house_text([6,10]),

        "人間関係":
            describe_planet("水星", "人との会話")
            + describe_planet("金星", "人との距離感")
            + describe_planet("月", "親しい関係")
            + house_text([7,11]),

        "自分の強み":
            describe_planet("太陽", "自分の持ち味")
            + describe_planet("木星", "可能性を広げる場面")
            + aspect_text([60,120], ["太陽","木星"])
            + "自分に合った方法を見つけることで、持ち味を活かせそうです。",

        "苦手なこと・課題":
            describe_planet("土星", "課題に向き合う姿勢")
            + aspect_text([90,180], list(planets))
            + "自分のペースを大切にしながら、考え方や行動に余裕を持つことが成長につながりそうです。",

        "才能・可能性":
            describe_planet("木星", "成長の方向性")
            + describe_planet("水星", "知識や表現")
            + describe_planet("天王星", "新しい発想")
            + describe_planet("海王星", "想像力")
            + describe_planet("冥王星", "深く取り組む力")
    }

    reading_html = ""

    for title, text in texts.items():

        reading_html += f"""
        <details style="border-bottom:
        1px solid #C9C0B4;padding:16px 0;">
        <summary style="cursor:pointer;
        font-size:15px;">{escape(title)}</summary>
        <p style="font-size:14px;
        line-height:2;">{escape(text)}</p>
        </details>
        """

    if unknown:

        reading_html += """
        <p style="font-size:11px;line-height:1.8;">
        出生時刻に依存する情報は、
        占い結果の判定から除外しています。
        </p>
        """

    reading_html += """
    <p style="font-size:11px;line-height:1.8;
    color:#48566B;margin-top:24px;">
    西洋占星術に基づく解釈であり、
    科学的な性格診断ではありません。
    </p>
    """

    result = header("あなたのホロスコープ")
    result += chart + notice + simple

    return result, detailed, reading_html


# 日付の選択肢を更新
def update_days(y, m, d):

    last_day = calendar.monthrange(
        int(y), int(m)
    )[1]

    return gr.update(
        choices=list(range(1, last_day+1)),
        value=min(int(d or 1), last_day)
    )


# アプリ画面
with gr.Blocks(title="natal") as demo:

    # 表紙
    with gr.Column(visible=True) as home:

        gr.HTML(header("HOROSCOPE"))

        gr.HTML(f"""
        <img src="data:image/png;base64,{cover_image}"
        style="width:85%;max-width:320px;
        margin:0 auto 20px;display:block;">
        """)

        with gr.Row():

            y = gr.Dropdown(
                choices=list(range(
                    datetime.now().year, 1899, -1
                )),
                value=2000,
                label="年"
            )

            m = gr.Dropdown(
                choices=list(range(1,13)),
                value=1,
                label="月"
            )

            d = gr.Dropdown(
                choices=list(range(1,32)),
                value=1,
                label="日"
            )

        with gr.Row():

            h = gr.Dropdown(
                choices=list(range(24)),
                value=12,
                label="時"
            )

            mi = gr.Dropdown(
                choices=list(range(60)),
                value=0,
                label="分"
            )

            unknown = gr.Checkbox(
                label="時刻不明",
                value=False
            )

        place = gr.Dropdown(
            choices=list(prefecture_data.keys()),
            value=None,
            label="出生地",
            interactive=True
        )

        create_button = gr.Button(
            "ホロスコープを作成する",
            elem_classes=["natal-button"]
        )

    # 結果画面
    with gr.Column(visible=False) as result_page:

        result_output = gr.HTML()

        detail_button = gr.Button(
            "詳しく見る",
            elem_classes=["natal-button"]
        )

        reading_output = gr.HTML()

        back_button = gr.Button(
            "最初の画面に戻る",
            elem_classes=["natal-button"]
        )

    # 詳細画面
    with gr.Column(visible=False) as detail_page:

        detail_output = gr.HTML()

        detail_back = gr.Button(
            "結果に戻る",
            elem_classes=["natal-button"]
        )

    # 日付の連携
    y.change(
        update_days, [y,m,d], d
    )

    m.change(
        update_days, [y,m,d], d
    )

    unknown.change(
        lambda v: (
            gr.update(interactive=not v),
            gr.update(interactive=not v)
        ),
        unknown, [h,mi]
    )

    # 計算と画面切り替え
    def create_result(*args):

        result, detail, reading = calculate_natal(*args)

        return (
            result, detail, reading,
            gr.update(visible=False),
            gr.update(visible=True),
            gr.update(visible=False)
        )

    create_button.click(
        create_result,
        inputs=[y,m,d,h,mi,unknown,place],
        outputs=[
            result_output,
            detail_output,
            reading_output,
            home,
            result_page,
            detail_page
        ]
    )

    detail_button.click(
        lambda: (
            gr.update(visible=False),
            gr.update(visible=True)
        ),
        outputs=[result_page,detail_page]
    )

    detail_back.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[result_page,detail_page]
    )

    back_button.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[home,result_page]
    )

print("natal Webアプリの構築：完了")


# === Original notebook cell 11 ===

#@title natal 占い文章・天体分布の追加

from collections import Counter
from html import escape
from datetime import datetime, timedelta

# 再実行しても元の計算機能を保持
if "_natal_original_calculate" not in globals():
    _natal_original_calculate = calculate_natal

# 星座別の解釈データ
# 見出し・長所・行動・課題・成長のヒント

natal_traits = {
    "牡羊座": (
        "最初の一歩を踏み出せる人",
        "誰も始めていないことにも飛び込める勇気",
        "思いついたら、まず行動して確かめたい",
        "結果を急ぐあまり、周囲を置いていく",
        "一度立ち止まって周囲の意見を聞く"
    ),
    "牡牛座": (
        "自分の心地よさを知っている人",
        "好きなものを大切に育て続ける粘り強さ",
        "自分が納得するまでじっくり考えたい",
        "慣れ親しんだものにこだわりすぎる",
        "小さな変化から新しい世界を試してみる"
    ),
    "双子座": (
        "好奇心が世界を広げる人",
        "新しい情報を吸収して人に伝える力",
        "気になることはすぐに調べたくなる",
        "興味が移ると途中で放り出してしまう",
        "面白いと思ったことを一つ深く掘り下げる"
    ),
    "蟹座": (
        "大切な人の居場所をつくる人",
        "人の気持ちを察し安心感を与える力",
        "心を許した相手にはとことん尽くしたい",
        "相手の気分に振り回されてしまう",
        "自分の気持ちも相手と同じくらい大切にする"
    ),
    "獅子座": (
        "自分らしく輝くことを知っている人",
        "自分の表現を通して周囲を元気にする力",
        "好きなことには堂々と情熱を注ぎたい",
        "認めてもらえないと急にやる気を失う",
        "評価よりも自分自身の満足を大切にする"
    ),
    "乙女座": (
        "小さな違いに気づける人",
        "細部に気を配り物事を整える力",
        "もっと良くできる方法を考えたくなる",
        "気になる部分が多すぎて満足できない",
        "完璧ではなくても完成させることを意識する"
    ),
    "天秤座": (
        "人と人の間に心地よさを生む人",
        "異なる意見を受け止め調和をつくる力",
        "みんなが納得できる答えを探したい",
        "周囲の反応を気にして決断を先延ばしにする",
        "自分が本当に望むことを先に考える"
    ),
    "蠍座": (
        "表面だけでは満足しない人",
        "一つのことを深く理解し追究する集中力",
        "本当に信頼できるものを見極めたい",
        "気になることをいつまでも引きずる",
        "手放すことも自分を守る選択だと考える"
    ),
    "射手座": (
        "知らない世界に心が躍る人",
        "新しい経験から可能性を見つける力",
        "自由に学び行動できる環境を求める",
        "細かな約束や確認を後回しにする",
        "自由な発想を具体的な計画につなげる"
    ),
    "山羊座": (
        "自分の力で未来を築く人",
        "目標に向かって着実に積み重ねる力",
        "やると決めたことは最後までやり遂げたい",
        "自分にも他人にも厳しくなりすぎる",
        "成果だけでなく途中の楽しさも味わう"
    ),
    "水瓶座": (
        "誰にも真似できない、あなただけの感性",
        "当たり前を疑い新しい可能性を見つける力",
        "世間の常識よりも自分が納得する答えを探したい",
        "自由を求める一方で自分の考えに固執する",
        "違う価値観にも面白さを見つける"
    ),
    "魚座": (
        "目に見えない魅力を感じ取る人",
        "想像力と豊かな感受性で人に寄り添う力",
        "言葉にならない気持ちまで感じ取りたい",
        "相手に合わせすぎて自分の希望を見失う",
        "優しさと自分を守る境界線を両立させる"
    )
}

# 恋愛に特化した解釈

natal_love = {
    "牡羊座": ("素直で情熱的な恋", "駆け引きよりも素直な好意", "恋の勢いだけで相手を判断する"),
    "牡牛座": ("穏やかに育てる愛", "安心できる時間と変わらない愛情", "安心を求めすぎて相手を束縛する"),
    "双子座": ("会話から始まる恋", "テンポの合う会話と新鮮な刺激", "刺激がなくなると気持ちが離れる"),
    "蟹座": ("心から安心できる場所", "気持ちを分かち合える温かな関係", "相手の愛情を何度も確認したくなる"),
    "獅子座": ("特別な存在でいたい恋", "素直な愛情表現と互いを認め合う関係", "愛情表現を相手にも求めすぎる"),
    "乙女座": ("小さな優しさに気づく恋", "誠実さと日常のさりげない気遣い", "相手の欠点を細かく気にする"),
    "天秤座": ("心地よく美しい関係", "対等で穏やかなパートナーシップ", "本音を隠して相手に合わせすぎる"),
    "蠍座": ("深く、揺るぎない愛", "表面的ではない深い信頼関係", "相手の気持ちを深読みしすぎる"),
    "射手座": ("一緒に世界を広げる恋", "自由と新しい体験を共有できる関係", "窮屈に感じると距離を置きたくなる"),
    "山羊座": ("時間をかけて築く信頼", "誠実で将来を考えられる関係", "慎重になりすぎて好意が伝わらない"),
    "水瓶座": ("恋人であり、一番の理解者", "互いの自由と個性を尊重する関係", "一人の時間を優先しすぎる"),
    "魚座": ("心と心が通い合う恋", "言葉を超えて気持ちを共有できる関係", "理想の相手像を重ねすぎる")
}

# 天体の分布を計算

def natal_chart_data(y, m, d, h, mi, unknown, place):

    birth = datetime(
        int(y), int(m), int(d),
        12 if unknown else int(h),
        0 if unknown else int(mi)
    )

    utc = birth - timedelta(hours=9)

    jd = swe.julday(
        utc.year, utc.month, utc.day,
        utc.hour + utc.minute / 60
    )

    lat, lon = prefecture_data[place]

    positions = {
        name: swe.calc_ut(jd, pid, swe.FLG_MOSEPH)[0][0] % 360
        for name, pid in planets.items()
    }

    chart_signs = {
        name: signs[int(deg // 30)]
        for name, deg in positions.items()
    }

    # 出生時刻不明の場合
    # その日に星座が変わる天体は解釈から除外
    if unknown:
        candidates = {
            name: set() for name in planets
        }

        midnight = birth.replace(hour=0, minute=0)

        for minute in range(1440):
            t = midnight + timedelta(
                minutes=minute, hours=-9
            )

            tjd = swe.julday(
                t.year, t.month, t.day,
                t.hour + t.minute / 60
            )

            for name, pid in planets.items():
                degree = swe.calc_ut(tjd, pid, swe.FLG_MOSEPH)[0][0]
                candidates[name].add(
                    signs[int((degree % 360) // 30)]
                )

        chart_signs = {
            name: next(iter(values))
            for name, values in candidates.items()
            if len(values) == 1
        }

    cusps, ascmc = swe.houses(
        jd, lat, lon, b'P'
    )

    house_numbers = {}

    for name, degree in positions.items():
        for i in range(12):
            start = cusps[i]
            end = cusps[(i + 1) % 12]

            if (degree - start) % 360 < (end - start) % 360:
                house_numbers[name] = i + 1
                break

    counts = {
        "上": sum(v >= 7 for v in house_numbers.values()),
        "下": sum(v <= 6 for v in house_numbers.values()),
        "左": sum(v in [10,11,12,1,2,3]
                 for v in house_numbers.values()),
        "右": sum(v in [4,5,6,7,8,9]
                 for v in house_numbers.values())
    }

    major_aspects = []

    if not unknown:
        for p1, p2 in combinations(positions, 2):

            distance = abs(
                positions[p1] - positions[p2]
            )

            distance = min(distance, 360-distance)

            for angle, tolerance in orb.items():
                diff = abs(distance-angle)

                if diff <= tolerance:
                    major_aspects.append(
                        (p1, p2, angle, diff)
                    )

    major_aspects.sort(key=lambda v: v[3])

    return {
        "signs": chart_signs,
        "counts": counts,
        "houses": house_numbers,
        "asc": signs[int((ascmc[0] % 360)//30)],
        "mc": signs[int((ascmc[1] % 360)//30)],
        "aspects": major_aspects,
        "unknown": unknown
    }


def natal_distribution_text(data):

    c = data["counts"]

    if data["unknown"]:
        return ""

    if c["上"] >= 7:
        vertical = (
            "仕事や社会との関わりを通じて、"
            "自分の可能性を広げていく配置です。"
        )
    elif c["下"] >= 7:
        vertical = (
            "身近な暮らしや自分の内面を充実させることが、"
            "活動するための土台になります。"
        )
    else:
        vertical = (
            "社会での活動と自分自身の生活、"
            "その両方を大切にするバランスです。"
        )

    if c["左"] >= 7:
        horizontal = (
            "人に任せるよりも、自分で方向性を決めて"
            "動き始めることに力を発揮します。"
        )
    elif c["右"] >= 7:
        horizontal = (
            "人との出会いや周囲からの刺激が、"
            "新しい可能性を開くきっかけになります。"
        )
    else:
        horizontal = (
            "自分の意思で動くことと、"
            "周囲との協力の両方を活かせる配置です。"
        )

    return vertical + horizontal


# 天体分布の解説図

def natal_distribution_html(data):

    descriptions = [
        ("上", "社会・外の世界",
         "仕事や社会との関わり",
         "M13 70 A57 57 0 0 1 127 70 Z"),

        ("下", "内面・身近な生活",
         "自分の内面や生活の基盤",
         "M13 70 A57 57 0 0 0 127 70 Z"),

        ("左", "自分から動く",
         "自分の意思で行動する",
         "M70 13 A57 57 0 0 0 70 127 Z"),

        ("右", "関わりの中で動く",
         "人や環境から影響を受ける",
         "M70 13 A57 57 0 0 1 70 127 Z")
    ]

    diagrams = ""

    for side, title, desc, path in descriptions:

        number = (
            "" if data["unknown"]
            else f'{data["counts"][side]}個'
        )

        lines = ""

        for i in range(12):

            a = i * np.pi / 6

            x = 70 + 57*np.cos(a)
            y = 70 + 57*np.sin(a)

            lines += (
                f'<line x1="70" y1="70" '
                f'x2="{x}" y2="{y}" '
                f'stroke="#48566B" '
                f'stroke-width="0.6"/>'
            )

        diagrams += f"""
        <div style="text-align:center;">
            <svg viewBox="0 0 140 140"
                 style="width:110px;max-width:90%;">
                <circle cx="70" cy="70" r="57"
                        fill="#F7F4EE"/>
                <path d="{path}"
                      fill="#D8C477"
                      opacity="0.65"/>
                {lines}
                <circle cx="70" cy="70" r="57"
                        fill="none"
                        stroke="#48566B"/>
            </svg>
            <div style="font-size:14px;">
                {side}半分 {number}
            </div>
            <div style="font-size:13px;margin:8px 0;">
                {title}
            </div>
            <div style="font-size:11px;color:#48566B;">
                {desc}
            </div>
        </div>
        """

    bars = ""

    if data["unknown"]:

        summary = """
        出生時刻が不明なため、天体の分布は判定していません。
        上の図は一般的な占星術の解説です。
        """

    else:

        for left, right in [("上","下"),("左","右")]:

            a = data["counts"][left]
            b = data["counts"][right]

            bars += f"""
            <div style="margin:20px 0;">
                <div style="display:flex;
                     justify-content:space-between;
                     font-size:12px;margin-bottom:7px;">
                    <span>{left}半分 {a}個</span>
                    <span>{right}半分 {b}個</span>
                </div>
                <div style="display:flex;height:7px;">
                    <div style="width:{a*10}%;
                         background:#B49A40;"></div>
                    <div style="width:{b*10}%;
                         background:#48566B;"></div>
                </div>
            </div>
            """

        summary = natal_distribution_text(data)

    return f"""
    <section style="padding:35px 12px;">
        <h2 style="text-align:center;
            font-weight:normal;font-size:21px;
            color:#302E2B;margin-bottom:8px;">
            天体の分布
        </h2>
        <p style="text-align:center;font-size:11px;
            color:#48566B;margin-bottom:30px;">
            星の配置から読み解くあなたの傾向
        </p>
        <div style="display:grid;
             grid-template-columns:1fr 1fr;
             gap:28px 14px;">
            {diagrams}
        </div>
        <div style="margin-top:35px;">
            {bars}
            <p style="font-size:14px;line-height:1.9;">
                {summary}
            </p>
        </div>
    </section>
    """


# 甘口・辛口の占い文章

def natal_reading(data, tone="甘口"):

    s = data["signs"]
    sweet = tone == "甘口"

    def get(planet):
        return natal_traits.get(s.get(planet))

    sun = get("太陽")
    moon = get("月")
    mercury = get("水星")
    venus = get("金星")
    mars = get("火星")
    jupiter = get("木星")
    saturn = get("土星")

    results = []

    # 1 基本性格
    if sun:

        if sweet:
            title = sun[0]
            body = (
                f"{sun[2]}。そんな気持ちを大切にするあなた。"
                f"あなたには、{sun[1]}があります。"
            )
        else:
            title = "そのこだわり、強すぎない？"
            body = (
                f"{sun[3]}ことはありませんか？"
                "自分では普通のつもりでも、周囲から見ると"
                "意外なほど自分のルールがはっきりしているのです。"
            )

        if moon:
            if moon == sun:
                body += (
                    "心の奥にある望みと普段の行動が重なりやすく、"
                    "自分らしさが自然と表に出るタイプです。"
                )
            elif sweet:
                body += (
                    f"一方、心を許せる場所では、"
                    f"「{moon[2]}」という気持ちも顔を出します。"
                    "その二つの個性が、あなたの奥行きです。"
                )
            else:
                body += (
                    f"心の内側では、{moon[3]}一面も。"
                    "自分の中にある違った望みに気づくことが大切です。"
                )

        if not data["unknown"]:
            asc_trait = natal_traits.get(data["asc"])
            if asc_trait:
                body += (
                    f"第一印象には「{asc_trait[0]}」"
                    "という雰囲気も表れます。"
                )

        results.append(("基本性格", title, body))

    else:
        results.append((
            "基本性格", "自分らしさを探して",
            "出生時刻によって太陽の星座が変わるため、"
            "基本性格の詳しい解釈は控えています。"
        ))

    # 2 恋愛傾向
    love = natal_love.get(s.get("金星"))

    if love:
        if sweet:
            title = love[0]
            body = (
                f"あなたが恋愛で大切にしたいのは、{love[1]}。"
                "ただ好きという気持ちだけではなく、"
                "一緒にいるときの心の満足感を大切にします。"
            )
            if mars:
                body += (
                    f"恋が動き始めると、"
                    f"「{mars[2]}」という一面も。"
                    "自分の気持ちを素直に伝えることが、"
                    "関係を育てるきっかけになります。"
                )
        else:
            title = "好きだからこそ、気をつけたいこと"
            body = (
                f"恋愛では、{love[2]}ことが弱点になりがち。"
                "相手にも自分と同じ愛し方を求めていませんか？"
                f"あなたが望んでいるのは、{love[1]}です。"
                "それを察してもらうのを待つより、"
                "自分の言葉で伝えてみてください。"
            )

        results.append(("恋愛傾向",title,body))

    # 3 仕事・適性
    if mercury and mars:

        if sweet:
            title = "あなたらしい力が発揮される場所"
            body = (
                f"仕事では、{mercury[1]}が持ち味。"
                f"取り組むときには「{mars[2]}」という"
                "自分なりのスタイルを持っています。"
                "その二つを活かせる環境では、"
                "自然とあなたらしい工夫が生まれます。"
            )
        else:
            title = "能力よりも、仕事の進め方が鍵"
            body = (
                f"考え方では{mercury[3]}ことがあり、"
                f"行動面では{mars[3]}ことも。"
                "できることが多いからといって、"
                "すべてを自分のやり方で進める必要はありません。"
                f"{mars[4]}ことを意識してみましょう。"
            )

        if not data["unknown"]:
            body += natal_distribution_text(data)

        results.append(("仕事・適性",title,body))

    # 4 人間関係
    if mercury:

        if sweet:
            title = "あなたといるから生まれる会話"
            body = (
                f"人と関わるときに活きるのは、{mercury[1]}。"
                "何気ない会話にもあなたらしい視点が表れます。"
                "相手に合わせることだけが、"
                "良い人間関係をつくる方法ではありません。"
            )
            if venus:
                body += (
                    f"親しい関係では、{venus[1]}も"
                    "あなたの魅力になります。"
                )
        else:
            title = "その伝え方、ちゃんと届いている？"
            body = (
                f"会話の中で、{mercury[3]}ことはありませんか？"
                "自分にとって自然な伝え方でも、"
                "相手が同じように受け取るとは限りません。"
                f"{mercury[4]}ことを心がけるだけで、"
                "人との距離は変わっていきます。"
            )

        results.append(("人間関係",title,body))

    # 5 自分の強み
    if sun and mars:

        if sweet:
            title = "自分では気づきにくい、あなたの武器"
            body = (
                f"あなたの持ち味は、{sun[1]}です。"
                f"さらに行動の場面では、{mars[1]}も活きます。"
                "自分では当たり前にやっていることほど、"
                "特別な能力だと気づきにくいもの。"
                "これまで人から感謝された場面を"
                "思い出してみてください。"
            )
        else:
            title = "その強み、眠らせたままにしていない？"
            body = (
                f"あなたには、{sun[1]}があります。"
                "でも、自分にとって簡単にできることを"
                "大したことではないと思っていませんか？"
                f"{mars[1]}と組み合わせ、"
                "実際の行動に移してこそ強みが活かされます。"
            )

        results.append(("自分の強み",title,body))

    # 6 苦手なこと・課題
    if saturn:

        if sweet:
            title = "苦手の中に隠れている成長の種"
            body = (
                f"{saturn[3]}ことが、"
                "自分の可能性を狭める場面もあります。"
                "それは欠点というより、"
                "大切にしている価値観の裏返しです。"
                f"まずは、{saturn[4]}ことから。"
                "苦手な部分を少しずつ扱えるようになると、"
                "今まで以上に自分らしく動けるはずです。"
            )
        else:
            title = "自分で自分を難しくしていない？"
            body = (
                f"{saturn[3]}。"
                "その癖を、仕方がないと片付けていませんか？"
                "同じ問題を繰り返すときは、"
                "周囲ではなく自分の選び方を見直す好機です。"
                f"まずは{saturn[4]}こと。"
                "いつものパターンを少し変えてみてください。"
            )

        results.append(("苦手なこと・課題",title,body))

    # 7 才能・可能性
    if jupiter:

        if sweet:
            title = "まだ知らない、自分の可能性"
            body = (
                f"あなたの可能性を広げる鍵は、{jupiter[1]}。"
                f"「{jupiter[2]}」と感じることの中に、"
                "新しい挑戦のヒントがあります。"
                "今できることだけで自分の未来を"
                "決めてしまう必要はありません。"
                "小さな興味を一つ育ててみることが、"
                "次の世界へつながっていきます。"
            )
        else:
            title = "いつかやりたい、で終わらせない"
            body = (
                f"あなたには、{jupiter[1]}という可能性があります。"
                "けれど、可能性は持っているだけでは"
                "何も変えてくれません。"
                f"{jupiter[3]}ことに気をつけながら、"
                "興味のあることを実際に始めてみること。"
                "未来を変えるのは、小さくても具体的な行動です。"
            )

        results.append(("才能・可能性",title,body))

    # 主要アスペクトによる補足
    extra = {}

    for p1,p2,angle,diff in data["aspects"]:

        if angle in (90,180):
            if "苦手なこと・課題" not in extra:
                extra["苦手なこと・課題"] = (
                    f"{p1}と{p2}の緊張関係は、"
                    "異なる欲求の折り合いをつけることも"
                    "テーマとして示しています。"
                )

        elif angle in (60,120):
            if "自分の強み" not in extra:
                extra["自分の強み"] = (
                    f"{p1}と{p2}の調和も、"
                    "異なる個性を組み合わせて活かす"
                    "ヒントになります。"
                )

    order = [
        "基本性格","恋愛傾向","仕事・適性",
        "人間関係","自分の強み",
        "苦手なこと・課題","才能・可能性"
    ]

    mapping = {
        item[0]: item[1:] for item in results
    }

    html = ""

    for i, category in enumerate(order):

        title,body = mapping.get(category,(
            "出生時刻について",
            "関連する天体の星座が出生時刻によって"
            "変わるため、詳しい解釈を控えています。"
        ))

        body += extra.get(category,"")

        opened = "open" if i == 0 else ""

        html += f"""
        <details {opened}
                 style="border-top:1px solid #BDB4A6;
                        padding:22px 0;">
            <summary style="
                cursor:pointer;
                font-size:19px;
                color:#48566B;
                padding:4px 0;">
                {escape(category)}
            </summary>
            <div style="padding:22px 0 10px;">
                <div style="
                    text-align:left;
                    font-size:17px;
                    font-weight:600;
                    margin-bottom:18px;
                    color:#302E2B;">
                    {escape(title)}
                </div>
                <div style="
                    text-align:left;
                    font-size:14px;
                    line-height:2;
                    color:#302E2B;">
                    {escape(body)}
                </div>
            </div>
        </details>
        """

    return f"""
    <div style="padding:15px 8px 30px;">
        {html}
        <div style="border-top:1px solid #BDB4A6;
                    padding-top:25px;
                    font-size:10px;
                    line-height:1.8;
                    color:#48566B;">
            この結果は西洋占星術に基づく解釈です。
            性格や将来を科学的に判定するものではありません。
        </div>
    </div>
    """

print("占い文章・天体分布：追加完了")


# === Original notebook cell 12 ===

#@title natal 最終版アプリ

css += """
.natal-tone {
    width:150px !important;
    margin:12px auto 25px !important;
    gap:10px !important;
}
.natal-tone button {
    min-width:0 !important;
    min-height:28px !important;
    height:28px !important;
    padding:4px 12px !important;
    font-size:12px !important;
    font-weight:normal !important;
    border-radius:0 !important;
    border:1px solid #48566B !important;
    box-shadow:none !important;
}
.natal-tone-active {
    background:#48566B !important;
    color:#F7F4EE !important;
}
.natal-tone-inactive {
    background:transparent !important;
    color:#48566B !important;
}
.natal-message-title {
    text-align:center;
    font-size:21px;
    font-weight:normal;
    margin:38px 0 16px;
    color:#302E2B;
}
"""

def final_create(y,m,d,h,mi,unknown,place):

    result, detail, old_reading = (
        _natal_original_calculate(
            y,m,d,h,mi,unknown,place
        )
    )

    data = natal_chart_data(
        y,m,d,h,mi,unknown,place
    )

    detail += natal_distribution_html(data)

    reading = natal_reading(data,"甘口")

    return (
        result,
        detail,
        reading,
        data,
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(visible=False),
        gr.update(
            elem_classes=["natal-tone-active"]
        ),
        gr.update(
            elem_classes=["natal-tone-inactive"]
        )
    )

def switch_sweet(data):

    return (
        natal_reading(data,"甘口"),
        gr.update(
            elem_classes=["natal-tone-active"]
        ),
        gr.update(
            elem_classes=["natal-tone-inactive"]
        )
    )

def switch_spicy(data):

    return (
        natal_reading(data,"辛口"),
        gr.update(
            elem_classes=["natal-tone-inactive"]
        ),
        gr.update(
            elem_classes=["natal-tone-active"]
        )
    )


with gr.Blocks(title="natal") as demo:

    chart_state = gr.State({})

    with gr.Column(visible=True) as home:

        gr.HTML(header("HOROSCOPE"))

        gr.HTML(f"""
        <img src="data:image/png;base64,{cover_image}"
        style="width:85%;max-width:320px;
        margin:0 auto;display:block;">
        """)

        with gr.Column(
            elem_classes=["natal-form"]
        ):

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "生年月日",
                    elem_classes=["natal-label"]
                )

                y = gr.Dropdown(
                    choices=list(range(
                        datetime.now().year,1899,-1
                    )),
                    value=2000,
                    show_label=False,
                    scale=1.4,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                m = gr.Dropdown(
                    choices=list(range(1,13)),
                    value=1,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                d = gr.Dropdown(
                    choices=list(range(1,32)),
                    value=1,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "出生時刻",
                    elem_classes=["natal-label"]
                )

                h = gr.Dropdown(
                    choices=list(range(24)),
                    value=12,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                mi = gr.Dropdown(
                    choices=list(range(60)),
                    value=0,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                unknown = gr.Checkbox(
                    label="時刻不明",
                    value=False,
                    min_width=76,
                    elem_classes=["natal-unknown"]
                )

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "出生地",
                    elem_classes=["natal-label"]
                )

                place = gr.Dropdown(
                    choices=list(
                        prefecture_data.keys()
                    ),
                    value=None,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

        create_button = gr.Button(
            "ホロスコープを作成する",
            elem_classes=[
                "natal-button","natal-create"
            ]
        )

    with gr.Column(
        visible=False
    ) as result_page:

        result_output = gr.HTML()

        detail_button = gr.Button(
            "詳しく見る",
            elem_classes=["natal-button"]
        )

        gr.HTML("""
        <div class="natal-message-title">
            あなたへのメッセージ
        </div>
        """)

        with gr.Row(
            elem_classes=["natal-tone"]
        ):

            sweet_button = gr.Button(
                "甘口",
                min_width=0,
                elem_classes=[
                    "natal-tone-active"
                ]
            )

            spicy_button = gr.Button(
                "辛口",
                min_width=0,
                elem_classes=[
                    "natal-tone-inactive"
                ]
            )

        reading_output = gr.HTML()

        back_button = gr.Button(
            "最初の画面に戻る",
            elem_classes=["natal-button"]
        )

    with gr.Column(
        visible=False
    ) as detail_page:

        detail_output = gr.HTML()

        detail_back = gr.Button(
            "結果に戻る",
            elem_classes=["natal-button"]
        )

    # 日付の連携

    y.change(update_days,[y,m,d],d)

    m.change(update_days,[y,m,d],d)

    unknown.change(
        lambda v: (
            gr.update(interactive=not v),
            gr.update(interactive=not v)
        ),
        unknown,[h,mi]
    )

    # ホロスコープ作成

    create_button.click(
        final_create,
        inputs=[y,m,d,h,mi,unknown,place],
        outputs=[
            result_output,
            detail_output,
            reading_output,
            chart_state,
            home,
            result_page,
            detail_page,
            sweet_button,
            spicy_button
        ]
    )

    # 甘口・辛口切り替え

    sweet_button.click(
        switch_sweet,
        inputs=[chart_state],
        outputs=[
            reading_output,
            sweet_button,
            spicy_button
        ]
    )

    spicy_button.click(
        switch_spicy,
        inputs=[chart_state],
        outputs=[
            reading_output,
            sweet_button,
            spicy_button
        ]
    )

    # 詳細画面

    detail_button.click(
        lambda: (
            gr.update(visible=False),
            gr.update(visible=True)
        ),
        outputs=[result_page,detail_page]
    )

    detail_back.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[result_page,detail_page]
    )

    # 入力画面へ戻る

    back_button.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[home,result_page]
    )

print("natal 最終版アプリ：構築完了")


# === Original notebook cell 13 ===

#@title natal 普通モード・天体分布の位置変更

import re

# 既存の甘口・辛口を保持
if "_natal_two_tone_reading" not in globals():
    _natal_two_tone_reading = natal_reading


def natal_reading(data, tone="普通"):

    if tone in ("甘口", "辛口"):
        return _natal_two_tone_reading(data, tone)

    s = data["signs"]

    def trait(name):
        return natal_traits.get(s.get(name))

    sun = trait("太陽")
    moon = trait("月")
    mercury = trait("水星")
    venus = trait("金星")
    mars = trait("火星")
    jupiter = trait("木星")
    saturn = trait("土星")

    results = {}

    # 基本性格
    if sun:
        title = sun[0]

        body = (
            f"「{sun[2]}」。そんな気持ちが、"
            "あなたらしさの根底にあります。"
            f"自然と発揮しているのは、{sun[1]}。"
            f"ただ、{sun[3]}こともあるでしょう。"
        )

        if moon and moon != sun:
            body += (
                f"一方、心を許せる場所では"
                f"「{moon[2]}」という一面も。"
                "普段の姿と心の奥にある望みは、"
                "必ずしも同じではありません。"
            )
        elif moon:
            body += (
                "心の中で大切にしていることと、"
                "普段の行動が重なりやすいタイプ。"
                "好き嫌いや自分なりの価値観が、"
                "自然と表に出る人です。"
            )

        results["基本性格"] = (title, body)

    # 恋愛傾向
    love = natal_love.get(s.get("金星"))

    if love:
        title = love[0]

        body = (
            f"あなたが恋愛で求めるのは、{love[1]}。"
            "好きという気持ちだけではなく、"
            "二人で過ごす時間の質も大切にするタイプです。"
            f"その一方で、{love[2]}ことも。"
            "相手を好きになるほど、"
            "自分の理想を重ねてしまうことがあります。"
        )

        if mars:
            body += (
                f"恋が動き始めると、"
                f"「{mars[2]}」という一面も顔を出します。"
                "お互いの愛情表現の違いを楽しめると、"
                "より心地よい関係を築けるでしょう。"
            )

        results["恋愛傾向"] = (title, body)

    # 仕事・適性
    if mercury and mars:
        title = "自分のスタイルで力を発揮する"

        body = (
            f"仕事で活かしたいのは、{mercury[1]}。"
            f"取り組むときには、"
            f"「{mars[2]}」というスタイルが表れます。"
            f"ただし、{mars[3]}ことには注意が必要。"
            "自分の得意な進め方と、"
            "周囲が求めていることを"
            "うまく組み合わせることが鍵になります。"
        )

        if not data["unknown"]:
            body += natal_distribution_text(data)
        else:
            body += (
                f"{mars[4]}ことも、"
                "自分の能力をより活かすヒントです。"
            )

        results["仕事・適性"] = (title, body)

    # 人間関係
    if mercury:
        title = "あなたらしい、人との距離感"

        body = (
            f"人との関わりの中で光るのは、{mercury[1]}。"
            "何気ない会話や意見交換にも、"
            "あなたならではの考え方が表れます。"
            f"一方、{mercury[3]}ことも。"
            "悪気がなくても、相手との受け取り方に"
            "違いが生まれることがあります。"
        )

        if venus:
            body += (
                f"親しい関係では、{venus[1]}も"
                "あなたの魅力になります。"
                "無理に誰とでも仲良くするより、"
                "お互いを尊重できる関係を育てたい人です。"
            )

        results["人間関係"] = (title, body)

    # 自分の強み
    if sun and mars:
        title = "当たり前の中に隠れた、あなたの武器"

        body = (
            f"あなたの強みの一つは、{sun[1]}。"
            f"実際に行動する場面では、{mars[1]}も"
            "力を発揮します。"
            "自分にとって自然にできることほど、"
            "特別な長所だと気づきにくいもの。"
            f"ただ、{sun[3]}と、"
            "せっかくの魅力が伝わりにくくなることも。"
            "これまで人から感謝された場面を"
            "思い出してみてください。"
            "そこに自分らしい強みを発見するヒントがあります。"
        )

        results["自分の強み"] = (title, body)

    # 苦手なこと・課題
    if saturn:
        title = "こだわりが、自分を縛るとき"

        body = (
            f"{saturn[3]}ことはありませんか？"
            "自分では必要だと思っていることが、"
            "いつの間にか自分を疲れさせていることもあります。"
            f"その背景には、{saturn[1]}という"
            "大切な個性があります。"
            "だからこそ、すべてを変える必要はありません。"
            f"まずは、{saturn[4]}ことを"
            "意識してみてください。"
            "自分の持ち味を残したまま、"
            "少し違うやり方を選ぶことも成長の一つです。"
        )

        results["苦手なこと・課題"] = (title, body)

    # 才能・可能性
    if jupiter:
        title = "まだ出会っていない、もう一人の自分"

        body = (
            f"あなたの世界を広げる鍵は、{jupiter[1]}。"
            f"「{jupiter[2]}」と感じる瞬間に、"
            "新しい可能性が隠れています。"
            "ただし、興味を持ったことが"
            "すべて自然に実現するわけではありません。"
            f"{jupiter[3]}ことには気をつけながら、"
            "小さな挑戦を積み重ねてみてください。"
            "今の自分にできることだけで、"
            "これからの可能性を決めなくてもいいのです。"
        )

        results["才能・可能性"] = (title, body)

    # アスペクトの補足
    for p1, p2, angle, diff in data["aspects"]:
        if angle in (60, 120) and "自分の強み" in results:
            title, body = results["自分の強み"]
            body += (
                f"{p1}と{p2}の調和も、"
                "異なる個性を組み合わせるヒントです。"
            )
            results["自分の強み"] = (title, body)
            break

    order = [
        "基本性格", "恋愛傾向", "仕事・適性",
        "人間関係", "自分の強み",
        "苦手なこと・課題", "才能・可能性"
    ]

    html = ""

    for i, category in enumerate(order):

        title, body = results.get(category, (
            "出生時刻について",
            "関連する天体の星座が出生時刻によって"
            "変わるため、詳しい解釈を控えています。"
        ))

        opened = "open" if i == 0 else ""

        html += f"""
        <details {opened}
            style="border-top:1px solid #BDB4A6;
                   padding:22px 0;">
            <summary style="cursor:pointer;
                font-size:19px;
                color:#48566B;
                padding:4px 0;">
                {escape(category)}
            </summary>

            <div style="padding:22px 0 10px;">

                <div style="text-align:left;
                    font-size:17px;
                    font-weight:600;
                    margin-bottom:18px;
                    color:#302E2B;">
                    {escape(title)}
                </div>

                <div style="text-align:left;
                    font-size:14px;
                    line-height:2;
                    color:#302E2B;">
                    {escape(body)}
                </div>

            </div>
        </details>
        """

    return f"""
    <div style="padding:15px 8px 30px;">
        {html}
        <div style="border-top:1px solid #BDB4A6;
            padding-top:25px;
            font-size:10px;
            line-height:1.8;
            color:#48566B;">
            この結果は西洋占星術に基づく解釈です。
            性格や将来を科学的に判定するものではありません。
        </div>
    </div>
    """


# 天体の分布をホロスコープ図の直下に配置

def insert_distribution(detail, data):

    distribution = natal_distribution_html(data)

    match = re.search(
        r"<img\b[^>]*>",
        detail,
        flags=re.IGNORECASE
    )

    if match:

        position = match.end()

        closing = re.match(
            r"\s*</div>",
            detail[position:],
            flags=re.IGNORECASE
        )

        if closing:
            position += closing.end()

        return (
            detail[:position]
            + distribution
            + detail[position:]
        )

    # 画像タグが見つからない場合の予備処理
    return detail + distribution


print("普通モード・天体分布の位置変更：完了")


# === Original notebook cell 14 ===

#@title natal 3モード対応アプリ

css += """
.natal-tone {
    width:216px !important;
    max-width:90% !important;
    margin:12px auto 25px !important;
    gap:10px !important;
}
.natal-tone button {
    min-width:0 !important;
    min-height:28px !important;
    height:28px !important;
    font-size:12px !important;
    font-weight:normal !important;
    padding:4px 8px !important;
    border-radius:0 !important;
    border:1px solid #48566B !important;
    box-shadow:none !important;
}
.natal-tone-active {
    background:#48566B !important;
    color:#F7F4EE !important;
}
.natal-tone-inactive {
    background:transparent !important;
    color:#48566B !important;
}
"""


def tone_styles(tone):

    return tuple(
        gr.update(
            elem_classes=[
                "natal-tone-active"
                if mode == tone
                else "natal-tone-inactive"
            ]
        )
        for mode in ["甘口", "普通", "辛口"]
    )


def create_three_modes(y,m,d,h,mi,unknown,place):

    if place not in prefecture_data:
        raise gr.Error("出生地を選択してください。")

    try:
        birth = datetime(
            int(y), int(m), int(d),
            12 if unknown else int(h),
            0 if unknown else int(mi)
        )
    except (ValueError, TypeError):
        raise gr.Error("生年月日・出生時刻を確認してください。")

    if birth.date() > (
        datetime.utcnow() + timedelta(hours=9)
    ).date():
        raise gr.Error("未来の日付は指定できません。")

    result, detail, old_reading = (
        _natal_original_calculate(
            y,m,d,h,mi,unknown,place
        )
    )

    data = natal_chart_data(
        y,m,d,h,mi,unknown,place
    )

    detail = insert_distribution(detail,data)

    return (
        result,
        detail,
        natal_reading(data,"普通"),
        data,
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(visible=False),
        *tone_styles("普通")
    )


def change_tone(data,tone):

    if not data:
        raise gr.Error(
            "先にホロスコープを作成してください。"
        )

    return (
        natal_reading(data,tone),
        *tone_styles(tone)
    )


with gr.Blocks(title="natal") as demo:

    chart_state = gr.State({})

    # 入力画面
    with gr.Column(visible=True) as home:

        gr.HTML(header("HOROSCOPE"))

        gr.HTML(f"""
        <img src="data:image/png;base64,{cover_image}"
            style="width:85%;max-width:320px;
            margin:0 auto;display:block;">
        """)

        with gr.Column(
            elem_classes=["natal-form"]
        ):

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "生年月日",
                    elem_classes=["natal-label"]
                )

                y = gr.Dropdown(
                    choices=list(range(
                        datetime.now().year,1899,-1
                    )),
                    value=2000,
                    show_label=False,
                    scale=1.4,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                m = gr.Dropdown(
                    choices=list(range(1,13)),
                    value=1,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                d = gr.Dropdown(
                    choices=list(range(1,32)),
                    value=1,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "出生時刻",
                    elem_classes=["natal-label"]
                )

                h = gr.Dropdown(
                    choices=list(range(24)),
                    value=12,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                mi = gr.Dropdown(
                    choices=list(range(60)),
                    value=0,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                unknown = gr.Checkbox(
                    label="時刻不明",
                    value=False,
                    min_width=76,
                    elem_classes=["natal-unknown"]
                )

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "出生地",
                    elem_classes=["natal-label"]
                )

                place = gr.Dropdown(
                    choices=list(
                        prefecture_data.keys()
                    ),
                    value=None,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

        create_button = gr.Button(
            "ホロスコープを作成する",
            elem_classes=[
                "natal-button",
                "natal-create"
            ]
        )

    # 結果画面
    with gr.Column(
        visible=False
    ) as result_page:

        result_output = gr.HTML()

        detail_button = gr.Button(
            "詳しく見る",
            elem_classes=["natal-button"]
        )

        gr.HTML("""
        <div class="natal-message-title">
            あなたへのメッセージ
        </div>
        """)

        with gr.Row(
            elem_classes=["natal-tone"]
        ):

            sweet_button = gr.Button(
                "甘口",
                min_width=0,
                elem_classes=[
                    "natal-tone-inactive"
                ]
            )

            normal_button = gr.Button(
                "普通",
                min_width=0,
                elem_classes=[
                    "natal-tone-active"
                ]
            )

            spicy_button = gr.Button(
                "辛口",
                min_width=0,
                elem_classes=[
                    "natal-tone-inactive"
                ]
            )

        reading_output = gr.HTML()

        back_button = gr.Button(
            "最初の画面に戻る",
            elem_classes=["natal-button"]
        )

    # 詳細画面
    with gr.Column(
        visible=False
    ) as detail_page:

        detail_output = gr.HTML()

        detail_back = gr.Button(
            "結果に戻る",
            elem_classes=["natal-button"]
        )

    # 日付・時刻の連携

    y.change(update_days,[y,m,d],d)
    m.change(update_days,[y,m,d],d)

    unknown.change(
        lambda v: (
            gr.update(interactive=not v),
            gr.update(interactive=not v)
        ),
        unknown,[h,mi]
    )

    # ホロスコープ作成

    create_button.click(
        create_three_modes,
        inputs=[y,m,d,h,mi,unknown,place],
        outputs=[
            result_output,
            detail_output,
            reading_output,
            chart_state,
            home,
            result_page,
            detail_page,
            sweet_button,
            normal_button,
            spicy_button
        ]
    )

    # 3モードの切り替え

    tone_outputs = [
        reading_output,
        sweet_button,
        normal_button,
        spicy_button
    ]

    sweet_button.click(
        lambda data: change_tone(data,"甘口"),
        inputs=[chart_state],
        outputs=tone_outputs
    )

    normal_button.click(
        lambda data: change_tone(data,"普通"),
        inputs=[chart_state],
        outputs=tone_outputs
    )

    spicy_button.click(
        lambda data: change_tone(data,"辛口"),
        inputs=[chart_state],
        outputs=tone_outputs
    )

    # 詳細画面へ移動

    detail_button.click(
        lambda: (
            gr.update(visible=False),
            gr.update(visible=True)
        ),
        outputs=[result_page,detail_page]
    )

    detail_back.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[result_page,detail_page]
    )

    # 入力画面へ戻る

    back_button.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[home,result_page]
    )


print("natal 3モード対応アプリ：構築完了")


# === Original notebook cell 15 ===

#@title natal ホロスコープ総合解釈エンジン

from collections import Counter
from html import escape

NATAL_MODES = ["甘口", "普通", "辛口"]

NATAL_CATEGORIES = [
    "基本性格",
    "恋愛傾向",
    "仕事・適性",
    "人間関係",
    "自分の強み",
    "苦手なこと・課題",
    "才能・可能性"
]

# 星座の性質を、天体の役割別に解釈する
# 行動・感情・思考・愛情・意欲の違いを区別する

NATAL_SIGNS = {
    "牡羊座": [
        "まずはやってみる",
        "気持ちを溜め込まず、すぐに切り替える",
        "結論から考える",
        "駆け引きのない素直な関係を好む",
        "競争や新しい挑戦に燃える",
        "先陣を切る勇気",
        "結果を急ぎすぎる"
    ],
    "牡牛座": [
        "自分のペースを守る",
        "慣れ親しんだ環境に安心する",
        "実際に確かめながら考える",
        "穏やかで安定した愛情を求める",
        "納得したことを着実に続ける",
        "簡単には揺らがない粘り強さ",
        "変化を受け入れるまでに時間がかかる"
    ],
    "双子座": [
        "知らないことに興味を持つ",
        "会話や気分転換で心を整える",
        "情報を集めて比較する",
        "会話の楽しさや知的な刺激に惹かれる",
        "変化のある環境で意欲が湧く",
        "情報をつなぎ合わせる柔軟さ",
        "興味が移ると集中が途切れる"
    ],
    "蟹座": [
        "大切なものを守る",
        "安心できる人や場所を求める",
        "相手の気持ちや背景を考える",
        "心を許し合える温かな関係を求める",
        "大切な人のためなら力を出せる",
        "人の気持ちを汲み取る優しさ",
        "身近な人の反応に影響されやすい"
    ],
    "獅子座": [
        "自分らしく堂々と表現する",
        "自分の存在を認めてもらうと嬉しい",
        "自分なりの考えをはっきり伝える",
        "特別な存在として大切にされたい",
        "情熱を注げることに全力を出す",
        "周囲を惹きつける表現力",
        "評価されないと意欲が落ちる"
    ],
    "乙女座": [
        "物事をより良い状態に整える",
        "身の回りが整うと安心する",
        "細かな違いや改善点を見つける",
        "誠実さや日常の気遣いに惹かれる",
        "具体的な課題を一つずつ解決する",
        "小さな違いを見逃さない観察力",
        "細部が気になりすぎる"
    ],
    "天秤座": [
        "異なる意見のバランスを取る",
        "穏やかな関係の中で安心する",
        "複数の立場から物事を考える",
        "対等で洗練された関係に惹かれる",
        "人との協力によって意欲が湧く",
        "異なる価値観を調整する力",
        "選択肢を考えすぎて決断が遅れる"
    ],
    "蠍座": [
        "表面よりも物事の本質を見る",
        "深く信頼できる関係を求める",
        "見えていない理由まで掘り下げる",
        "深く揺るぎない信頼関係を求める",
        "一つのことに徹底的に集中する",
        "本質を見抜く洞察力",
        "簡単には気持ちを手放せない"
    ],
    "射手座": [
        "知らない世界へ踏み出す",
        "自由に動けると心が軽くなる",
        "細部よりも全体像から考える",
        "一緒に世界を広げられる人に惹かれる",
        "新しい経験や目標に意欲が湧く",
        "可能性を広げる大胆な発想",
        "細かな確認を後回しにする"
    ],
    "山羊座": [
        "目標に向かって着実に進む",
        "見通しが立つと安心する",
        "現実的な結果を考える",
        "誠実で信頼できる関係を求める",
        "目標を決めると粘り強く取り組む",
        "積み重ねを成果に変える力",
        "自分にも他人にも厳しくなる"
    ],
    "水瓶座": [
        "世間の常識より自分の納得を選ぶ",
        "自分だけの時間や自由を必要とする",
        "既存の考え方にとらわれず考える",
        "個性と自由を尊重し合う関係に惹かれる",
        "新しい仕組みや独自の発想に意欲が湧く",
        "当たり前を別の角度から見る力",
        "自由を求めながら自分の考えに固執する"
    ],
    "魚座": [
        "感覚や想像力を大切にする",
        "周囲の雰囲気を敏感に感じ取る",
        "直感やイメージから考える",
        "気持ちが深く通じ合う関係を求める",
        "心を動かされることに意欲が湧く",
        "想像力と豊かな共感力",
        "周囲に合わせすぎて自分の希望を見失う"
    ]
}

# 星座ごとの基本性格の見出し
# 甘口・普通・辛口の順番

NATAL_TITLES = {
    "牡羊座": [
        "誰よりも早く、最初の一歩を",
        "考えるより先に、動いている",
        "その勢い、ちょっと待って"
    ],
    "牡牛座": [
        "自分の幸せを知っている人",
        "急がない。でも、簡単には諦めない",
        "マイペースにもほどがある？"
    ],
    "双子座": [
        "好奇心が世界を広げていく",
        "知りたいことが多すぎる",
        "次の興味へ、もう移動中？"
    ],
    "蟹座": [
        "大切な人にとっての安心できる場所",
        "優しさの奥にある、強い愛着",
        "気にしなくていいことまで気にしてない？"
    ],
    "獅子座": [
        "あなたにしか出せない輝き",
        "好きなことには、とことん情熱的",
        "褒められないと充電切れ？"
    ],
    "乙女座": [
        "誰も気づかない小さな違いに",
        "気づいてしまうから、放っておけない",
        "その完璧、どこまで必要？"
    ],
    "天秤座": [
        "人と人をつなぐ美しい感性",
        "みんなの意見も、自分の気持ちも",
        "考えすぎて、まだ決まらない"
    ],
    "蠍座": [
        "深く知るほど見えてくる魅力",
        "浅く広くより、狭く深く",
        "気になること、掘りすぎ注意"
    ],
    "射手座": [
        "可能性に限界をつくらない人",
        "知らない世界が、たまらなく好き",
        "その自由、予定まで忘れてない？"
    ],
    "山羊座": [
        "積み重ねが未来をつくる",
        "夢を見るより、実現する",
        "自分にも他人にも厳しすぎ？"
    ],
    "水瓶座": [
        "誰にも真似できない、あなただけの感性",
        "世間の常識より、自分の納得。",
        "自由人という名の、こだわり強めな人"
    ],
    "魚座": [
        "見えないものまで感じ取る才能",
        "現実と想像の間を自由に行き来する",
        "人の気持ちまで背負いすぎ"
    ]
}

# ASC：外から見た印象

NATAL_ASC = dict(zip(
    NATAL_SIGNS.keys(),
    [
        "率直で行動的",
        "落ち着いていて穏やか",
        "話しやすく好奇心旺盛",
        "親しみやすく温かい",
        "存在感があり堂々としている",
        "きちんとしていて控えめ",
        "感じがよく洗練されている",
        "静かでどこかミステリアス",
        "明るく開放的",
        "真面目でしっかりしている",
        "個性的で型にはまらない",
        "柔らかく親しみやすい"
    ]
))

# ハウスは文章に専門用語として表示せず
# 個性が表れる場面の判断に使用

NATAL_HOUSE_AREAS = {
    1: "自分の表現や第一印象",
    2: "自分の価値観や所有するもの",
    3: "会話や身近な学び",
    4: "家庭や安心できる居場所",
    5: "趣味や創造的な活動",
    6: "日常の仕事や習慣",
    7: "一対一の人間関係",
    8: "深い信頼や共有するもの",
    9: "新しい知識や未知の世界",
    10: "仕事や社会的な活動",
    11: "仲間や共通の目標",
    12: "一人の時間や内面の世界"
}

# 天体ごとの占星術上のテーマ

NATAL_PLANET_MEANINGS = {
    "太陽": "自分らしい生き方",
    "月": "心の安心や感情",
    "水星": "考え方や伝え方",
    "金星": "好みや愛情",
    "火星": "行動力や意欲",
    "木星": "成長や可能性",
    "土星": "責任や慎重さ",
    "天王星": "独立性や変化",
    "海王星": "想像力や理想",
    "冥王星": "物事を深く追究する力"
}

# アスペクトの解釈
# 実在する天体の組み合わせだけを使用

NATAL_ASPECT_PAIRS = {
    frozenset(["太陽","月"]): (
        "自分らしい生き方",
        "心が求める安心"
    ),
    frozenset(["金星","火星"]): (
        "愛情の求め方",
        "気持ちを行動に移す力"
    ),
    frozenset(["水星","土星"]): (
        "思考や言葉",
        "慎重さ"
    ),
    frozenset(["水星","天王星"]): (
        "思考や言葉",
        "独創的な発想"
    ),
    frozenset(["太陽","天王星"]): (
        "自分らしさ",
        "独立したい気持ち"
    ),
    frozenset(["月","海王星"]): (
        "感情",
        "想像力や感受性"
    ),
    frozenset(["太陽","土星"]): (
        "自分の望む生き方",
        "責任感"
    ),
    frozenset(["火星","土星"]): (
        "行動したい気持ち",
        "慎重に進めたい気持ち"
    ),
    frozenset(["金星","土星"]): (
        "愛情",
        "信頼を築く慎重さ"
    ),
    frozenset(["月","天王星"]): (
        "心の安心",
        "自由を求める気持ち"
    ),
    frozenset(["木星","土星"]): (
        "可能性を広げる力",
        "現実的な判断"
    ),
    frozenset(["火星","冥王星"]): (
        "行動力",
        "物事を徹底的に追究する力"
    )
}

# 4元素・3区分・2区分

def natal_balance(data):

    zodiac = list(NATAL_SIGNS.keys())

    elements = ["火","土","風","水"] * 3
    modalities = ["活動","不動","柔軟"] * 4
    polarities = ["陽","陰"] * 6

    ec = Counter()
    mc = Counter()
    pc = Counter()

    for sign in data["signs"].values():

        if sign not in zodiac:
            continue

        i = zodiac.index(sign)

        ec[elements[i]] += 1
        mc[modalities[i]] += 1
        pc[polarities[i]] += 1

    return {
        "elements": dict(ec),
        "modalities": dict(mc),
        "polarities": dict(pc)
    }


def natal_dominant(counts, ratio=0.5):

    if not counts:
        return None

    total = sum(counts.values())

    ordered = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    name, count = ordered[0]

    if len(ordered) > 1:
        if count == ordered[1][1]:
            return None

    if count / total < ratio:
        return None

    return name


# 解釈と根拠をセットで管理

def natal_interpret(data):

    s = data["signs"]
    unknown = data["unknown"]

    facts = {
        category: []
        for category in NATAL_CATEGORIES
    }

    def add(category, key, text, source):

        facts[category].append({
            "key": key,
            "text": text,
            "source": source
        })

    def trait(planet, index):

        sign = s.get(planet)

        if sign not in NATAL_SIGNS:
            return None

        return NATAL_SIGNS[sign][index]

    # 基本性格：太陽・月・ASC

    sun = trait("太陽",0)
    moon = trait("月",1)

    if sun:
        add(
            "基本性格","identity",sun,
            f"太陽：{s['太陽']}"
        )

        add(
            "基本性格","challenge",
            trait("太陽",6),
            f"太陽：{s['太陽']}"
        )

    if moon:
        add(
            "基本性格","emotion",moon,
            f"月：{s['月']}"
        )

    if not unknown:

        asc = data.get("asc")

        if asc in NATAL_ASC:
            add(
                "基本性格","appearance",
                NATAL_ASC[asc],
                f"ASC：{asc}"
            )

        # 1ハウスの特徴的な天体

        for planet, text in [
            ("天王星","型にはまらない独自の雰囲気"),
            ("海王星","柔らかく想像力を感じさせる雰囲気"),
            ("冥王星","静かでも印象に残る存在感"),
            ("土星","慎重で落ち着いた雰囲気"),
            ("木星","おおらかで開放的な雰囲気")
        ]:

            if data["houses"].get(planet) == 1:

                add(
                    "基本性格","first_house",
                    text,
                    f"{planet}：第1ハウス"
                )

    # 恋愛：金星・月・火星

    if trait("金星",3):

        add(
            "恋愛傾向","love",
            trait("金星",3),
            f"金星：{s['金星']}"
        )

        add(
            "恋愛傾向","challenge",
            natal_love[s["金星"]][2],
            f"金星：{s['金星']}"
        )

    if moon:
        add(
            "恋愛傾向","emotion",moon,
            f"月：{s['月']}"
        )

    if trait("火星",4):

        add(
            "恋愛傾向","action",
            trait("火星",4),
            f"火星：{s['火星']}"
        )

    # 仕事：水星・火星・MC

    if trait("水星",2):

        add(
            "仕事・適性","thinking",
            trait("水星",2),
            f"水星：{s['水星']}"
        )

    if trait("火星",4):

        add(
            "仕事・適性","action",
            trait("火星",4),
            f"火星：{s['火星']}"
        )

        add(
            "仕事・適性","challenge",
            trait("火星",6),
            f"火星：{s['火星']}"
        )

    if not unknown:

        mc = data.get("mc")

        if mc in NATAL_SIGNS:

            add(
                "仕事・適性","direction",
                NATAL_SIGNS[mc][5],
                f"MC：{mc}"
            )

    # 人間関係：水星・金星・月

    if trait("水星",2):

        add(
            "人間関係","thinking",
            trait("水星",2),
            f"水星：{s['水星']}"
        )

        add(
            "人間関係","challenge",
            trait("水星",6),
            f"水星：{s['水星']}"
        )

    if trait("金星",3):

        add(
            "人間関係","love",
            trait("金星",3),
            f"金星：{s['金星']}"
        )

    if moon:

        add(
            "人間関係","emotion",moon,
            f"月：{s['月']}"
        )

    # 強み：太陽・水星・火星

    for planet in ["太陽","水星","火星"]:

        if trait(planet,5):

            add(
                "自分の強み","strength",
                trait(planet,5),
                f"{planet}：{s[planet]}"
            )

    # 課題：土星・火星

    if trait("土星",6):

        add(
            "苦手なこと・課題","challenge",
            trait("土星",6),
            f"土星：{s['土星']}"
        )

    if trait("火星",6):

        add(
            "苦手なこと・課題","action_challenge",
            trait("火星",6),
            f"火星：{s['火星']}"
        )

    # 才能：木星・水星

    if trait("木星",5):

        add(
            "才能・可能性","growth",
            trait("木星",5),
            f"木星：{s['木星']}"
        )

    if trait("水星",5):

        add(
            "才能・可能性","skill",
            trait("水星",5),
            f"水星：{s['水星']}"
        )

    # 木星が入るハウス

    if not unknown:

        jhouse = data["houses"].get("木星")

        if jhouse in NATAL_HOUSE_AREAS:

            add(
                "才能・可能性","area",
                NATAL_HOUSE_AREAS[jhouse],
                f"木星：第{jhouse}ハウス"
            )

    # 天体の分布

    if not unknown:

        c = data["counts"]

        for side, text in [
            ("上","社会との関わり"),
            ("下","身近な生活や自分の内面"),
            ("左","自分の意思で動き始めること"),
            ("右","人や環境との関わり")
        ]:

            if c[side] >= 7:

                category = (
                    "仕事・適性"
                    if side in ["上","下"]
                    else "人間関係"
                )

                add(
                    category,"distribution",text,
                    f"{side}半分：{c[side]}天体"
                )

    # 全体の星座バランス

    balance = natal_balance(data)

    element = natal_dominant(
        balance["elements"], 0.4
    )

    element_text = {
        "火":"情熱や行動力",
        "土":"現実感覚や安定性",
        "風":"知性や情報交換",
        "水":"感受性や共感力"
    }

    if element:

        add(
            "自分の強み","balance",
            element_text[element],
            f"4元素：{balance['elements']}"
        )

    modality = natal_dominant(
        balance["modalities"], 0.5
    )

    modality_text = {
        "活動":"自分から物事を始める力",
        "不動":"一つのことを持続させる力",
        "柔軟":"変化に合わせて対応する力"
    }

    if modality:

        add(
            "自分の強み","modality",
            modality_text[modality],
            f"3区分：{balance['modalities']}"
        )

    polarity = natal_dominant(
        balance["polarities"], 0.7
    )

    if polarity:

        add(
            "基本性格","polarity",
            "外の世界への働きかけ"
            if polarity == "陽"
            else "内面でじっくり受け止めること",
            f"2区分：{balance['polarities']}"
        )

    # アスペクトは実際に成立したものだけ

    for p1,p2,angle,diff in data["aspects"]:

        pair = frozenset([p1,p2])

        if pair not in NATAL_ASPECT_PAIRS:
            continue

        a,b = NATAL_ASPECT_PAIRS[pair]

        if angle in (60,120):

            add(
                "自分の強み","harmony",
                f"{a}と{b}を組み合わせやすい",
                f"{p1}×{p2}：{angle}度"
            )

        elif angle in (90,180):

            add(
                "苦手なこと・課題","tension",
                f"{a}と{b}の間で葛藤しやすい",
                f"{p1}×{p2}：{angle}度"
            )

        elif angle == 0:

            add(
                "基本性格","conjunction",
                f"{a}と{b}が結びつきやすい",
                f"{p1}×{p2}：0度"
            )

    return facts


print("ホロスコープ総合解釈エンジン：追加完了")


# === Original notebook cell 16 ===

#@title natal キャッチーな文章と項目別ボタン

def natal_compose(category, facts, data, mode):

    rows = facts[category]

    def get(key):
        return next(
            (r["text"] for r in rows
             if r["key"] == key),
            ""
        )

    def all_values(key):
        return list(dict.fromkeys(
            r["text"] for r in rows
            if r["key"] == key
        ))

    mode_index = NATAL_MODES.index(mode)

    if not rows:
        return (
            "出生時刻について",
            "確定できる天体配置が不足しているため、"
            "この項目の詳しい解釈は控えています。"
        )

    parts = []

    # 基本性格

    if category == "基本性格":

        sun_sign = data["signs"].get("太陽")

        title = NATAL_TITLES.get(
            sun_sign,
            [
                "あなたらしい個性",
                "心と行動のバランス",
                "自分の中のこだわり"
            ]
        )[mode_index]

        identity = get("identity")
        emotion = get("emotion")
        appearance = get("appearance")
        challenge = get("challenge")
        first_house = get("first_house")

        if mode == "甘口":

            if identity:
                parts.append(
                    f"「{identity}」。"
                    "そんな生き方が、あなたの持ち味です。"
                )

            if appearance:
                parts.append(
                    f"第一印象は{appearance}。"
                )

            if first_house:
                parts.append(
                    f"そこに{first_house}も加わります。"
                )

            if emotion:
                parts.append(
                    f"心を整える鍵は、{emotion}こと。"
                    "自分が心地よいと感じる時間も、"
                    "大切な個性の一部です。"
                )

        elif mode == "普通":

            if identity:
                parts.append(
                    f"{identity}。"
                    "これがあなたの基本スタイル。"
                )

            if appearance:
                parts.append(
                    f"外から見ると{appearance}。"
                )

            if first_house:
                parts.append(
                    f"さらに、{first_house}を"
                    "感じさせるところも。"
                )

            if emotion:
                parts.append(
                    f"心の内側では、{emotion}ことを"
                    "大切にしています。"
                )

            if challenge:
                parts.append(
                    f"その一方で、{challenge}一面も。"
                )

        else:

            if challenge:
                parts.append(
                    f"{challenge}。"
                    "思い当たることはありませんか？"
                )

            if identity:
                parts.append(
                    f"基本的には「{identity}」人。"
                )

            if appearance:
                parts.append(
                    f"周囲には{appearance}印象を"
                    "与えるタイプです。"
                )

            if emotion:
                parts.append(
                    f"でも、心の中では{emotion}ことが"
                    "必要なのです。"
                )

        conjunction = get("conjunction")

        if conjunction and mode == "普通":
            parts.append(conjunction + "配置です。")

        polarity = get("polarity")

        if polarity and len("".join(parts)) < 160:
            parts.append(
                f"全体としては、{polarity}も"
                "特徴の一つです。"
            )

    # 恋愛傾向

    elif category == "恋愛傾向":

        titles = [
            "あなたの心が惹かれるもの",
            "好きになる理由、心地よくいられる理由",
            "恋愛にも、自分なりのルール"
        ]

        sign = data["signs"].get("金星")

        if sign in natal_love:
            titles[0] = natal_love[sign][0]

        title = titles[mode_index]

        love = get("love")
        emotion = get("emotion")
        action = get("action")
        challenge = get("challenge")

        if mode == "辛口" and challenge:
            parts.append(
                f"恋愛では、{challenge}ことも。"
                "好きな相手だからこそ、"
                "自分の求める関係にこだわる面があります。"
            )

        if love:
            parts.append(
                f"あなたは、{love}タイプ。"
                "どんな関係なら心から楽しめるのか、"
                "そこに恋愛の好みが表れます。"
            )

        if emotion:
            parts.append(
                f"親しい関係でも、{emotion}ことが"
                "心の安心につながります。"
            )

        if action and mode != "辛口":
            parts.append(
                f"行動面では、{action}一面もあります。"
            )

        if challenge and mode == "普通":
            parts.append(
                f"ただ、{challenge}ことには注意。"
            )

    # 仕事・適性

    elif category == "仕事・適性":

        title = [
            "あなたの力が輝く環境",
            "得意な仕事には、理由がある",
            "仕事の癖、出ていませんか？"
        ][mode_index]

        thinking = get("thinking")
        action = get("action")
        direction = get("direction")
        challenge = get("challenge")
        distribution = get("distribution")

        if mode == "辛口" and challenge:
            parts.append(
                f"仕事では、{challenge}ところが"
                "課題になりやすいタイプ。"
            )

        if thinking:
            parts.append(
                f"頭の使い方は「{thinking}」。"
            )

        if action:
            parts.append(
                f"行動するときは、{action}タイプです。"
            )

        if direction:
            parts.append(
                f"社会の中で活かしたい持ち味は、"
                f"{direction}。"
            )

        if distribution:
            parts.append(
                f"特に{distribution}が"
                "活動の重要なテーマになります。"
            )

        if challenge and mode == "普通":
            parts.append(
                f"ただし、{challenge}一面もあります。"
            )

    # 人間関係

    elif category == "人間関係":

        title = [
            "あなたならではの人との関わり方",
            "人との距離感にも、自分らしさ",
            "その考え方、伝わっていますか？"
        ][mode_index]

        thinking = get("thinking")
        emotion = get("emotion")
        love = get("love")
        challenge = get("challenge")
        distribution = get("distribution")

        if mode == "辛口" and challenge:
            parts.append(
                f"人と話すとき、{challenge}ことも。"
            )

        if thinking:
            parts.append(
                f"会話の中では、{thinking}傾向があります。"
            )

        if emotion:
            parts.append(
                f"心の安心には、{emotion}ことが大切。"
            )

        if love:
            parts.append(
                f"親しい人との関係では、{love}タイプです。"
            )

        if distribution:
            parts.append(
                f"人との関わり方にも、"
                f"{distribution}という傾向が表れます。"
            )

        if challenge and mode == "普通":
            parts.append(
                f"その一方で、{challenge}一面もあります。"
            )

    # 自分の強み

    elif category == "自分の強み":

        strengths = all_values("strength")

        title = [
            "あなたの中にある、確かな魅力",
            "自分では普通。でも、それが強み。",
            "その強み、使いこなせていますか？"
        ][mode_index]

        if strengths:

            if mode == "辛口":
                parts.append(
                    "自分にとって自然にできることほど、"
                    "意識して使わないともったいないもの。"
                )

            parts.append(
                "あなたの持ち味は、"
                + "、".join(strengths)
                + "。"
            )

        balance = get("balance")
        modality = get("modality")
        harmony = get("harmony")

        if balance:
            parts.append(
                f"全体のバランスからも、"
                f"{balance}が特徴として読み取れます。"
            )

        if modality:
            parts.append(
                f"物事への取り組み方では、"
                f"{modality}も持ち味です。"
            )

        if harmony:
            parts.append(
                f"また、{harmony}ことも"
                "強みの一つです。"
            )

    # 苦手なこと・課題

    elif category == "苦手なこと・課題":

        title = [
            "苦手な部分にも、成長のヒント",
            "いつものパターンには理由がある",
            "その癖、そろそろ見直しどき？"
        ][mode_index]

        challenge = get("challenge")
        action = get("action_challenge")
        tension = get("tension")

        if challenge:

            if mode == "甘口":
                parts.append(
                    f"{challenge}ことが、"
                    "乗り越えたいテーマの一つ。"
                )

            elif mode == "普通":
                parts.append(
                    f"{challenge}。"
                    "そんな場面が、自分の課題を"
                    "知るきっかけになります。"
                )

            else:
                parts.append(
                    f"{challenge}。"
                    "自分でも気づかないうちに、"
                    "繰り返していませんか？"
                )

        if action and action != challenge:
            parts.append(
                f"行動面では、{action}ところにも"
                "気を配りたいタイプです。"
            )

        if tension:
            parts.append(
                f"さらに、{tension}配置もあります。"
                "どちらかを否定するより、"
                "両方の欲求を理解することが大切です。"
            )

    # 才能・可能性

    elif category == "才能・可能性":

        title = [
            "まだ知らない、あなたの可能性",
            "才能を伸ばすなら、この方向",
            "可能性だけで終わらせない"
        ][mode_index]

        growth = get("growth")
        skill = get("skill")
        area = get("area")

        if growth:
            parts.append(
                f"あなたの世界を広げる鍵は、{growth}。"
            )

        if skill and skill != growth:
            parts.append(
                f"さらに、{skill}を活かすことも"
                "可能性を広げるヒントです。"
            )

        if area:
            parts.append(
                f"特に、{area}に関わる経験が、"
                "成長のテーマとして読み取れます。"
            )

        if mode == "甘口":
            parts.append(
                "興味を持ったことから、"
                "少しずつ世界を広げてみてください。"
            )

        elif mode == "辛口":
            parts.append(
                "可能性は、実際に試してこそ"
                "自分のものになります。"
            )

    return title, "".join(dict.fromkeys(parts))


# 全項目・全モードを事前生成する
# 切り替え時に再計算や新しい性格生成は行わない

def natal_all_readings(data):

    facts = natal_interpret(data)

    readings = {}

    for category in NATAL_CATEGORIES:

        readings[category] = {}

        for mode in NATAL_MODES:

            title, body = natal_compose(
                category,
                facts,
                data,
                mode
            )

            readings[category][mode] = {
                "title": title,
                "body": body
            }

    return readings, facts


# 項目ごとに独立したモード切り替え
# ラジオボタンとCSSで表示するため
# 切り替え時のサーバー再計算は不要

def natal_individual_reading(data):

    readings, facts = natal_all_readings(data)

    html = ""

    for i, category in enumerate(NATAL_CATEGORIES):

        opened = ""

        controls = ""
        panels = ""

        for j, mode in enumerate(NATAL_MODES):

            item = readings[category][mode]

            rid = f"natal-mode-{i}-{j}"
            checked = "checked" if mode == "普通" else ""

            controls += f"""
            <input type="radio"
                id="{rid}"
                name="natal-tone-{i}"
                class="natal-radio mode-{j}"
                {checked}>
            <label for="{rid}"
                class="natal-tone-label">
                {mode}
            </label>
            """

            panels += f"""
            <div class="natal-reading-panel panel-{j}">
                <div class="natal-reading-headline">
                    {escape(item["title"])}
                </div>
                <div class="natal-reading-body">
                    {escape(item["body"])}
                </div>
            </div>
            """

        html += f"""
        <details class="natal-category" {opened}>

            <summary>
                <span class="natal-category-name">
                    {escape(category)}
                </span>
            </summary>

            <div class="natal-category-content">
                {controls}
                {panels}
            </div>

        </details>
        """

    return f"""
    <div class="natal-reading-list">
        <div class="natal-message-title">
            あなたへのメッセージ
        </div>
        {html}
        <div class="natal-reading-note">
            この結果は西洋占星術に基づく解釈です。
            性格や将来を科学的に判定するものではありません。
        </div>
    </div>
    """


# デザイン

css += """
.natal-reading-list {
    padding: 15px 8px 30px;
    color: #302E2B;
}
.natal-category {
    position: relative;
    border-top: 1px solid #BDB4A6;
    padding: 20px 0;
}
.natal-category summary {
    cursor: pointer;
    color: #48566B;
    font-size: 17px;
    min-height: 24px;
    padding: 0;
    list-style-position: inside;
}
.natal-category-name {
    font-weight: 400;
}
.natal-category-content {
    padding-top: 22px;
}
.natal-reading-headline {
    font-size: 17px;
    font-weight: 600;
    line-height: 1.7;
    text-align: left;
    margin: 6px 0 18px;
    color: #302E2B;
}
.natal-reading-body {
    font-size: 14px;
    line-height: 2;
    text-align: left;
    color: #302E2B;
}
.natal-category .natal-radio {
    position: absolute;
    opacity: 0;
    width: 1px;
    height: 1px;
    padding: 0 !important;
}
.natal-category .natal-tone-label {
    position: absolute;
    top: 21px;
    width: 42px;
    height: 23px;
    line-height: 21px;
    text-align: center;
    border: 1px solid #48566B;
    background: #EAE3D8;
    color: #48566B;
    font-size: 11px;
    cursor: pointer;
    border-radius: 0;
    box-sizing: border-box;
}
.natal-category .mode-0 + label {
    left: 175px;
}
.natal-category .mode-1 + label {
    left: 223px;
}
.natal-category .mode-2 + label {
    left: 271px;
}
.natal-category .natal-radio:checked + label {
    background: #48566B;
    color: #F7F4EE;
}
.natal-category .natal-radio:focus-visible + label {
    outline: 2px solid #48566B;
    outline-offset: 2px;
}
.natal-category .natal-reading-panel {
    display: none;
}
.natal-category .mode-0:checked ~ .panel-0,
.natal-category .mode-1:checked ~ .panel-1,
.natal-category .mode-2:checked ~ .panel-2 {
    display: block;
}
.natal-category:not([open]) .natal-tone-label {
    display: none;
}
.natal-reading-note {
    border-top: 1px solid #BDB4A6;
    padding-top: 22px;
    font-size: 10px;
    line-height: 1.8;
    color: #48566B;
}
@media (max-width: 480px) {
    .natal-reading-list {
        padding-left: 2px;
        padding-right: 2px;
    }
    .natal-category summary {
        font-size: 14px;
    }
    .natal-category .natal-tone-label {
        width: 34px;
        font-size: 10px;
    }
    .natal-category .mode-0 + label {
        left: 145px;
    }
    .natal-category .mode-1 + label {
        left: 183px;
    }
    .natal-category .mode-2 + label {
        left: 221px;
    }
}
"""

print("項目別の文章と切り替えボタン：追加完了")


# === Original notebook cell 17 ===

#@title natal 総合解釈版アプリ

def create_natal_complete(y,m,d,h,mi,unknown,place):

    if place not in prefecture_data:
        raise gr.Error("出生地を選択してください。")

    try:

        birth = datetime(
            int(y),int(m),int(d),
            12 if unknown else int(h),
            0 if unknown else int(mi)
        )

    except (ValueError,TypeError):

        raise gr.Error(
            "生年月日・出生時刻を確認してください。"
        )

    today = (
        datetime.utcnow() + timedelta(hours=9)
    ).date()

    if birth.date() > today:
        raise gr.Error(
            "未来の日付は指定できません。"
        )

    # 既存のホロスコープ計算と描画を維持

    result, detail, old_reading = (
        _natal_original_calculate(
            y,m,d,h,mi,unknown,place
        )
    )

    data = natal_chart_data(
        y,m,d,h,mi,unknown,place
    )

    # 天体の分布はホロスコープ図の直下

    detail = insert_distribution(
        detail,data
    )

    reading = natal_individual_reading(data)

    return (
        result,
        detail,
        reading,
        data,
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(visible=False)
    )


with gr.Blocks(title="natal") as demo:

    chart_state = gr.State({})

    # 入力画面

    with gr.Column(visible=True) as home:

        gr.HTML(header("HOROSCOPE"))

        gr.HTML(f"""
        <img src="data:image/png;base64,{cover_image}"
        style="width:85%;max-width:320px;
        margin:0 auto;display:block;">
        """)

        with gr.Column(
            elem_classes=["natal-form"]
        ):

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "生年月日",
                    elem_classes=["natal-label"]
                )

                y = gr.Dropdown(
                    choices=list(range(
                        datetime.now().year,1899,-1
                    )),
                    value=2000,
                    show_label=False,
                    scale=1.4,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                m = gr.Dropdown(
                    choices=list(range(1,13)),
                    value=1,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                d = gr.Dropdown(
                    choices=list(range(1,32)),
                    value=1,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "出生時刻",
                    elem_classes=["natal-label"]
                )

                h = gr.Dropdown(
                    choices=list(range(24)),
                    value=12,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                mi = gr.Dropdown(
                    choices=list(range(60)),
                    value=0,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

                unknown = gr.Checkbox(
                    label="時刻不明",
                    value=False,
                    min_width=76,
                    elem_classes=["natal-unknown"]
                )

            with gr.Row(
                elem_classes=["natal-input-row"]
            ):

                gr.HTML(
                    "出生地",
                    elem_classes=["natal-label"]
                )

                place = gr.Dropdown(
                    choices=list(
                        prefecture_data.keys()
                    ),
                    value=None,
                    show_label=False,
                    min_width=0,
                    elem_classes=["natal-field"]
                )

        create_button = gr.Button(
            "ホロスコープを作成する",
            elem_classes=[
                "natal-button",
                "natal-create"
            ]
        )

    # 結果画面

    with gr.Column(
        visible=False
    ) as result_page:

        result_output = gr.HTML()

        detail_button = gr.Button(
            "詳しく見る",
            elem_classes=["natal-button"]
        )

        reading_output = gr.HTML()

        back_button = gr.Button(
            "最初の画面に戻る",
            elem_classes=["natal-button"]
        )

    # 詳細画面

    with gr.Column(
        visible=False
    ) as detail_page:

        detail_output = gr.HTML()

        detail_back = gr.Button(
            "結果に戻る",
            elem_classes=["natal-button"]
        )

    # 日付・時刻の連携

    y.change(update_days,[y,m,d],d)
    m.change(update_days,[y,m,d],d)

    unknown.change(
        lambda v: (
            gr.update(value=12, interactive=False) if v else gr.update(interactive=True),
            gr.update(value=0, interactive=False) if v else gr.update(interactive=True)
        ),
        unknown,[h,mi]
    )

    # ホロスコープ作成

    create_button.click(
        create_natal_complete,
        inputs=[
            y,m,d,h,mi,unknown,place
        ],
        outputs=[
            result_output,
            detail_output,
            reading_output,
            chart_state,
            home,
            result_page,
            detail_page
        ]
    )

    # 詳細画面

    detail_button.click(
        lambda: (
            gr.update(visible=False),
            gr.update(visible=True)
        ),
        outputs=[result_page,detail_page]
    )

    detail_back.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[result_page,detail_page]
    )

    # 入力画面に戻る

    back_button.click(
        lambda: (
            gr.update(visible=True),
            gr.update(visible=False)
        ),
        outputs=[home,result_page]
    )


print("natal 総合解釈版アプリ：構築完了")


# === Original notebook cell 18 ===

#@title natal 日常・本音・ギャップを描く占い文章

from html import escape

# ==================================================
# 星座 × 天体の役割別の解釈辞書
#
# 0 太陽：生き方
# 1 月　：感情・安心感
# 2 水星：思考・会話
# 3 金星：好み・恋愛
# 4 火星：行動・意欲
# 5 木星：成長・可能性
# 6 土星：課題・責任
#
# 各項目は「持ち味」「注意点」の組み合わせ
# ==================================================

NATAL_DAILY = {

    "牡羊座": [
        (
            "誰かが始めるのを待つより、自分が最初に動きたい人。",
            "思い立ったらすぐ行動。周りがまだ準備中でも、先に進んでしまうことがあります。"
        ),
        (
            "嫌なことがあっても、気持ちを切り替えて次へ進みたいタイプです。",
            "感情が動いた瞬間は、つい反応がストレートになりがち。"
        ),
        (
            "遠回しな説明より、結論を先に知りたいタイプ。",
            "答えが見えると、相手の話を最後まで聞く前に結論を出してしまうことも。"
        ),
        (
            "好きなら好きと伝えたい。駆け引きのない、素直な恋愛に惹かれます。",
            "恋が始まると勢いがつきやすく、相手とのペースの違いを見落とすことも。"
        ),
        (
            "難しそうなことほど、挑戦したくなる行動派です。",
            "すぐに結果が出ないと、気持ちが先に走ってしまいがち。"
        ),
        (
            "初めてのことに挑戦するたび、自分の世界が広がっていきます。",
            "新しい挑戦を増やしすぎると、一つひとつを育てる時間が足りなくなります。"
        ),
        (
            "勇気を出すべき場面と、待つべき場面を見極めることが成長のテーマ。",
            "自分から動くことに責任を感じすぎたり、失敗を恐れて踏み出せなくなったりすることも。"
        )
    ],

    "牡牛座": [
        (
            "人に急かされるより、自分が納得できるペースで進みたい人。",
            "一度決めたことはなかなか変えません。慣れたやり方を手放すのにも時間が必要です。"
        ),
        (
            "好きな食べ物や心地よい空間など、身近な楽しみが心の充電になります。",
            "慣れない環境や急な予定変更には、思った以上に疲れることも。"
        ),
        (
            "聞いただけでは納得せず、自分で確かめてから判断したいタイプ。",
            "じっくり考える分、急いで結論を求められるのは苦手です。"
        ),
        (
            "特別なイベントより、何気ない毎日の中に愛情を感じる人。",
            "大切な関係ほど変化を嫌い、安心できる形にこだわりがちです。"
        ),
        (
            "始めるまでは慎重。でも、やると決めたら簡単には投げ出しません。",
            "途中で方向転換するよう求められると、すぐには気持ちがついていかないことも。"
        ),
        (
            "好きなものや得意なことを長く育てることで、可能性が広がります。",
            "慣れた環境に満足すると、新しい経験を試す機会を逃すことがあります。"
        ),
        (
            "自分の価値や生活の安定を、時間をかけて築くことがテーマです。",
            "安心を失うことへの不安から、必要な変化まで避けてしまうことも。"
        )
    ],

    "双子座": [
        (
            "知らないことを知る瞬間が好き。好奇心が次の行動につながる人です。",
            "おもしろそうなものが次々に見つかるので、一つのことだけに集中するのは苦手な場合も。"
        ),
        (
            "気持ちが重くなったときは、誰かと話したり気分転換したりすると心が軽くなります。",
            "考えることで気持ちを整理しようとして、本音を後回しにすることも。"
        ),
        (
            "気になる言葉を見つけると、つい調べたくなるタイプ。情報をつなぐのが得意です。",
            "頭の中では次の話題に進んでいて、説明が飛んでしまうことがあります。"
        ),
        (
            "会話のテンポが合うことは、恋愛でも大事なポイントです。",
            "同じことの繰り返しになると、関係に新鮮さを求めたくなることも。"
        ),
        (
            "変化のある仕事や複数のことを扱う場面で、意欲が湧きます。",
            "興味が別の方向に向くと、途中の作業が残ってしまいがち。"
        ),
        (
            "学んだことを人に伝えたり、異なる情報を結びつけたりすることで世界が広がります。",
            "知識を増やすことに夢中になり、深く掘り下げる機会を逃すことも。"
        ),
        (
            "考えを整理し、自分の言葉で伝えることが成長のテーマです。",
            "間違ったことを言わないようにと考えすぎて、発言をためらうことがあります。"
        )
    ],

    "蟹座": [
        (
            "大切な人や身近な居場所を守ることに、自分らしさを感じる人です。",
            "身近な人のことになると、普段以上に感情が動きやすくなります。"
        ),
        (
            "外で頑張った分、安心できる場所に帰って気持ちをゆるめたいタイプ。",
            "親しい人のちょっとした態度が、思った以上に心に残ることも。"
        ),
        (
            "言葉そのものだけでなく、その人がどんな気持ちで話しているのかも気になります。",
            "相手の気持ちを考えすぎて、言葉の裏まで読み取ろうとすることも。"
        ),
        (
            "気を張らずに過ごせる関係や、何気ない気遣いに愛情を感じます。",
            "好きな人の反応が気になると、安心できる言葉を求めすぎることも。"
        ),
        (
            "自分のためだけでなく、大切な人のためなら驚くほど力が出るタイプ。",
            "感情が落ち着かないと、行動する意欲にも影響が出ることがあります。"
        ),
        (
            "人を支えたり、安心して過ごせる環境を育てたりする経験が可能性を広げます。",
            "身近な人を大切にするあまり、新しい世界に踏み出す機会を逃すことも。"
        ),
        (
            "自分の安心できる居場所と、心の境界線を築くことがテーマです。",
            "誰かを守る責任を背負いすぎて、自分の気持ちを後回しにすることがあります。"
        )
    ],

    "獅子座": [
        (
            "好きなことには堂々と情熱を注ぎたい。自分らしく表現することを大切にします。",
            "自分の思いや努力を軽く扱われると、思った以上に気持ちが冷めることも。"
        ),
        (
            "自分の存在や頑張りを認めてもらえると、心から嬉しくなるタイプ。",
            "平気な顔をしていても、評価されなかったことが心に残る場合があります。"
        ),
        (
            "自分がどう感じ、どう考えているかを、はっきり伝えたい人です。",
            "思い入れのある話では、自分の考えを伝えることに夢中になりがち。"
        ),
        (
            "大切な人には愛情を惜しみません。自分も特別な存在として扱われたい人です。",
            "好意が伝わっている実感がないと、物足りなく感じることがあります。"
        ),
        (
            "自分が心から好きだと思えることには、集中して情熱を注ぎます。",
            "やっていることに誇りを持てないと、意欲を保つのが難しくなることも。"
        ),
        (
            "自分の感性やアイデアを形にし、人に届ける経験が可能性を広げます。",
            "周囲の評価ばかりを気にすると、自分が本当に楽しめることを見失いがちです。"
        ),
        (
            "人からの評価とは別に、自分自身の表現を認めることが成長のテーマ。",
            "恥をかきたくない気持ちから、本当はやりたいことを控えることも。"
        )
    ],

    "乙女座": [
        (
            "小さな違いにもよく気づく人。もっと良くできる部分を見つけると、放っておけません。",
            "気になることを次々に見つけて、なかなか満足できないことも。"
        ),
        (
            "身の回りや予定が整理されると、気持ちまで落ち着くタイプ。",
            "やるべきことが残っていると、休んでいても頭の中では作業が続きがち。"
        ),
        (
            "説明を聞くときも、具体的にどうするのかまで確認したくなる人です。",
            "細かな違いや不備が気になり、全体像を見失うこともあります。"
        ),
        (
            "大げさな愛情表現より、日常のさりげない気遣いに心を動かされます。",
            "相手を大切に思うからこそ、細かな改善点まで気になる場合も。"
        ),
        (
            "目の前の課題を整理して、一つずつ解決することに力を発揮します。",
            "十分にできていても、さらに手直しをして時間を使いすぎることも。"
        ),
        (
            "知識や技術を磨き、実際に誰かの役に立てる経験が可能性を広げます。",
            "まだ準備が足りないと考え、挑戦するタイミングを逃しがちです。"
        ),
        (
            "自分に求める基準と、現実に必要な基準を区別することが成長のテーマ。",
            "小さな失敗を重く受け止め、自分に厳しくなりすぎることがあります。"
        )
    ],

    "天秤座": [
        (
            "自分だけでなく、相手にとっても納得できる形を探したい人。",
            "両方の立場が理解できるからこそ、どちらを選ぶか迷ってしまうことも。"
        ),
        (
            "穏やかな会話や心地よい人間関係が、気持ちを整える助けになります。",
            "周囲の空気が悪いと、自分に直接関係のないことでも落ち着かなくなりがち。"
        ),
        (
            "一つの意見を聞いても、別の立場から見たらどうなのかを自然と考えます。",
            "いろいろな可能性を考えるうちに、結論が後回しになることも。"
        ),
        (
            "一緒にいて無理がなく、対等に付き合える相手に惹かれます。",
            "関係を壊したくない気持ちから、本音を飲み込んでしまう場合があります。"
        ),
        (
            "人と協力しながら進めることで、意欲やアイデアが生まれます。",
            "相手の反応を待ちすぎて、自分から動くタイミングを逃すことも。"
        ),
        (
            "人との出会いや異なる価値観に触れる経験が、新しい可能性につながります。",
            "周囲からの評価に合わせすぎると、自分の進みたい方向が曖昧になります。"
        ),
        (
            "人との調和と、自分の意思を両立させることが成長のテーマ。",
            "誰かをがっかりさせないようにと考え、自分の選択を後回しにすることも。"
        )
    ],

    "蠍座": [
        (
            "表面的な説明だけでは満足しない人。本当の理由や本質を知りたくなります。",
            "一度気になったことは、簡単には頭から離れません。"
        ),
        (
            "誰にでも心を開くわけではありませんが、本当に信頼できる人との関係を大切にします。",
            "深く感じ取った気持ちは、すぐに切り替えられないことも。"
        ),
        (
            "言葉の奥にある理由まで知りたくなるタイプ。納得するまで掘り下げます。",
            "気になる点を追究するうちに、必要以上に考え込む場合があります。"
        ),
        (
            "広く浅い関係より、心の深い部分まで理解し合える関係に惹かれます。",
            "相手の気持ちを知りたいあまり、言葉や態度を深読みすることも。"
        ),
        (
            "本気になったことには、周囲が驚くほど集中できるタイプ。",
            "途中でやめることが難しく、必要以上にエネルギーを注いでしまうことも。"
        ),
        (
            "一つの分野を深く追究する経験が、あなたならではの可能性を育てます。",
            "一つのテーマに集中しすぎると、別の選択肢が見えにくくなります。"
        ),
        (
            "信頼することと、手放すことのバランスが成長のテーマ。",
            "大切にしているものを失う不安から、気持ちや関係に強くこだわることも。"
        )
    ],

    "射手座": [
        (
            "知らない世界があると、つい覗いてみたくなる人。新しい経験に心が躍ります。",
            "細かなルールに縛られると、急に窮屈さを感じることも。"
        ),
        (
            "気分が落ちたときは、場所を変えたり新しいことを始めたりすると心が軽くなります。",
            "重い気持ちに長く向き合うより、別のことに意識を向けたくなる場合も。"
        ),
        (
            "細部を一つずつ確認するより、まず全体像や意味を理解したいタイプ。",
            "大きな方向性が見えると、細かな確認を後回しにしがちです。"
        ),
        (
            "好きな人とは、一緒に新しい経験を楽しみたい。お互いの自由も大切です。",
            "関係が窮屈になると、少し距離を置きたくなることがあります。"
        ),
        (
            "新しい目標や未知の体験が見つかると、一気に意欲が湧くタイプ。",
            "先の可能性に夢中になると、目の前の細かな作業が後回しになることも。"
        ),
        (
            "学びや旅、異なる文化や考え方に触れることが、新しい可能性を広げます。",
            "興味の範囲を広げすぎて、一つひとつの経験を十分に深められない場合も。"
        ),
        (
            "自由に広げた理想を、具体的な形にすることが成長のテーマ。",
            "正しい答えを求めすぎて、自分と異なる考え方を受け入れにくいことがあります。"
        )
    ],

    "山羊座": [
        (
            "夢や理想を語るだけでなく、実際に形にすることを大切にする人。",
            "自分で決めた目標には厳しく、十分に頑張っていても満足しにくい場合があります。"
        ),
        (
            "先の見通しが立ち、やるべきことが整理されると安心するタイプ。",
            "人に弱いところを見せるより、自分で何とかしようとすることも。"
        ),
        (
            "おもしろいアイデアでも、実際に使えるのかまで考えたい人です。",
            "現実的に考えるあまり、可能性を早い段階で絞ってしまうことも。"
        ),
        (
            "口先の優しさより、約束を守ることや誠実な行動に愛情を感じます。",
            "慎重に関係を進める分、気持ちが相手に伝わるまで時間がかかる場合も。"
        ),
        (
            "目標を決めると、時間がかかっても着実に積み重ねていけるタイプ。",
            "成果を優先するあまり、休むタイミングを逃すことがあります。"
        ),
        (
            "経験を積み上げ、信頼される仕事を形にすることが可能性を広げます。",
            "目に見える成果にこだわり、すぐには役立たない経験を避けてしまうことも。"
        ),
        (
            "責任を果たすことと、自分を追い込みすぎないことの両立がテーマ。",
            "もっと頑張らなければと考え、達成したことまで過小評価する場合があります。"
        )
    ],

    "水瓶座": [
        (
            "世間の常識より、自分の納得。みんながそうしているから、という理由だけでは動きません。",
            "新しい考え方には興味があるのに、自分の価値観は意外なほど頑固です。"
        ),
        (
            "誰かと過ごす時間も楽しいけれど、一人の時間も欠かせない人です。",
            "気持ちに踏み込まれすぎると、少し距離を置きたくなることがあります。"
        ),
        (
            "当たり前とされていることにも、本当にそれが一番いい方法なの？と考えるタイプ。",
            "自分の中で答えが出ていると、別の意見をすぐには受け入れられないことも。"
        ),
        (
            "どんなに好きな相手でも、お互いの世界や自由は大切にしたい人です。",
            "自分では自然な距離感のつもりでも、相手には少しドライに見えることがあります。"
        ),
        (
            "決められたやり方を繰り返すより、新しい仕組みや工夫を考えると意欲が湧きます。",
            "納得できないルールに従う場面では、やる気を保つのが難しくなることも。"
        ),
        (
            "異なる価値観や新しい技術に触れ、独自のアイデアを形にすることで世界が広がります。",
            "新しい発想を重視するあまり、すでにある方法の良さを見落とすことも。"
        ),
        (
            "自分らしさを守りながら、人と協力することが成長のテーマです。",
            "周囲に合わせることへの抵抗から、必要な協力まで避けてしまう場合があります。"
        )
    ],

    "魚座": [
        (
            "目に見える理由だけでなく、自分の感覚や心が動くことを大切にする人。",
            "周囲の気持ちを受け止めすぎて、自分が何を望んでいたのか分からなくなることも。"
        ),
        (
            "音楽や物語、ぼんやりと想像を巡らせる時間が心の休息になります。",
            "その場の空気や人の感情に影響され、気づかないうちに疲れることも。"
        ),
        (
            "言葉だけでは説明できないものを、イメージや感覚で理解するタイプ。",
            "頭の中では分かっていても、順序立てて説明するのに苦労することがあります。"
        ),
        (
            "言葉にしなくても気持ちが通じるような、心のつながりを大切にします。",
            "相手に理想を重ねすぎて、現実との違いを見落とすことも。"
        ),
        (
            "義務感だけで動くより、心から共感できることに意欲が湧きます。",
            "気持ちが乗らないときは、行動に移すまで時間がかかる場合も。"
        ),
        (
            "想像力や人への共感を、表現や創作、人を支えることに活かすと世界が広がります。",
            "理想を思い描くことに夢中になり、具体的な一歩が後回しになることも。"
        ),
        (
            "自分の感受性を大切にしながら、現実との境界線を保つことが成長のテーマ。",
            "人の気持ちまで背負い込み、自分の負担に気づくのが遅れる場合があります。"
        )
    ]
}


# ==================================================
# ASC：人に与える第一印象
# ==================================================

NATAL_DAILY_ASC = {
    "牡羊座": "第一印象は、率直で行動的。自分の意思をはっきり持っているように見られます。",
    "牡牛座": "第一印象は、穏やかで落ち着いた人。ゆったりとした雰囲気を感じさせます。",
    "双子座": "第一印象は、話しやすく好奇心旺盛。軽やかな雰囲気を持っています。",
    "蟹座": "第一印象は、親しみやすく温かい人。相手を安心させる雰囲気があります。",
    "獅子座": "第一印象は、堂々としていて存在感のある人。自然と目を引く雰囲気です。",
    "乙女座": "第一印象は、きちんとしていて控えめ。細かなところまで気を配る人に見られます。",
    "天秤座": "第一印象は、感じがよく洗練された人。穏やかで接しやすい雰囲気があります。",
    "蠍座": "第一印象は、静かでどこかミステリアス。簡単には内面を読み取れない雰囲気です。",
    "射手座": "第一印象は、明るく開放的。自由な雰囲気を感じさせる人です。",
    "山羊座": "第一印象は、真面目でしっかりした人。落ち着いた信頼感があります。",
    "水瓶座": "第一印象は、個性的で型にはまらない人。どこか独自の空気感があります。",
    "魚座": "第一印象は、柔らかく親しみやすい人。穏やかな雰囲気を感じさせます。"
}


# ==================================================
# 第1ハウスに天体がある場合の追加解釈
# ==================================================

NATAL_FIRST_HOUSE = {
    "太陽": "自分らしさが表に出やすく、存在感のある印象です。",
    "月": "気分や感情が自然と表情に出やすいところがあります。",
    "水星": "言葉や会話を通して、知的な印象を与えるタイプ。",
    "金星": "親しみやすさや柔らかな魅力が、自然と表に出ます。",
    "火星": "行動力や意志の強さを感じさせる雰囲気もあります。",
    "木星": "おおらかで開放的な印象を与えるところもあります。",
    "土星": "慎重で落ち着いた雰囲気も持ち合わせています。",
    "天王星": "どこか普通ではない、型にはまらない空気感も魅力の一つ。",
    "海王星": "柔らかく、少し不思議な雰囲気を感じさせます。",
    "冥王星": "多くを語らなくても、どこか印象に残る存在感があります。"
}


# ==================================================
# アスペクトから読み取れる具体的な特徴
#
# 調和：60度・120度
# 葛藤：90度・180度
# 合　：0度
# ==================================================

NATAL_DAILY_ASPECTS = {

    frozenset(["太陽","月"]): (
        "自分が進みたい方向と、心が求めることを自然に結びつけやすい人です。",
        "やりたいことと、本当は安心したい気持ちがぶつかることも。",
        "自分の気持ちと生き方が密接につながっている配置です。"
    ),

    frozenset(["太陽","天王星"]): (
        "人と違う発想を、自分らしい生き方につなげられるタイプ。",
        "自分らしくいたい気持ちが強く、周囲の期待とぶつかる場合も。",
        "自分らしさと自由へのこだわりが、強く結びついています。"
    ),

    frozenset(["太陽","土星"]): (
        "自分で決めた目標に責任を持ち、時間をかけて実現する力があります。",
        "やりたいことがあっても、責任や失敗への不安がブレーキになることも。",
        "自分らしく生きることと、責任を果たすことが密接につながっています。"
    ),

    frozenset(["月","天王星"]): (
        "自分の気持ちを大切にしながら、自由な環境を楽しめるタイプ。",
        "安心できる場所が欲しいのに、自由を奪われると離れたくなることも。",
        "心の安定には、自由に過ごせる環境が重要な意味を持ちます。"
    ),

    frozenset(["月","海王星"]): (
        "人の感情や場の雰囲気を、言葉になる前に感じ取る感性があります。",
        "相手の気持ちと自分の気持ちが混ざり、疲れてしまうことも。",
        "感情と想像力が結びつきやすく、心の世界が豊かな配置です。"
    ),

    frozenset(["水星","天王星"]): (
        "違う分野の知識を組み合わせ、思いがけないアイデアを見つける力があります。",
        "自分の考えが先に進みすぎて、周囲との理解に差が生まれることも。",
        "思考と独創性が結びつき、既存の枠にとらわれない発想を生みます。"
    ),

    frozenset(["水星","土星"]): (
        "複雑な情報を整理し、筋道を立てて考えることに力を発揮します。",
        "間違えたくない気持ちから、考えすぎて言葉が出にくくなることも。",
        "考え方には慎重さや責任感が強く結びついています。"
    ),

    frozenset(["金星","火星"]): (
        "好きという気持ちを、素直な行動につなげやすいタイプ。",
        "惹かれる相手と、実際に求める関係が一致しないことも。",
        "愛情や好みと、行動する意欲が密接につながっています。"
    ),

    frozenset(["金星","土星"]): (
        "大切な関係を時間をかけて育て、信頼を積み重ねる力があります。",
        "好きだからこそ慎重になり、素直に気持ちを表せないことも。",
        "愛情には慎重さや責任感が強く結びついています。"
    ),

    frozenset(["火星","土星"]): (
        "勢いだけでなく、粘り強く行動を続ける力があります。",
        "今すぐ動きたい自分と、失敗を避けたい自分がぶつかることも。",
        "行動する力と慎重さが、密接につながっています。"
    ),

    frozenset(["木星","土星"]): (
        "大きな可能性を思い描くだけでなく、現実的な形にしていく力があります。",
        "挑戦したい気持ちと、現実的に考える慎重さの間で迷うことも。",
        "可能性を広げることと、現実的な判断が強く結びついています。"
    ),

    frozenset(["火星","冥王星"]): (
        "本気になったことに対して、粘り強く力を注ぐことができます。",
        "一度本気になると、力を抜くタイミングが難しくなることも。",
        "行動力と物事を徹底的に追究する性質が結びついています。"
    )
}


# ==================================================
# 天体の分布に基づく具体的な解釈
# ==================================================

NATAL_DAILY_DISTRIBUTION = {
    "上": "自分の力を社会の中で試したり、外の世界と関わったりすることが大切なテーマです。",
    "下": "外での活動だけでなく、身近な暮らしや自分の内面を充実させることが活動の土台です。",
    "左": "周りに決めてもらうより、自分で方向性を決めて動くことを大切にします。",
    "右": "人との出会いや周囲からの刺激が、自分の世界を広げるきっかけになります。"
}


# ==================================================
# 見出し用の星座別キーワード
# ==================================================

NATAL_DAILY_KEYWORDS = {
    "牡羊座": "行動力",
    "牡牛座": "自分のペース",
    "双子座": "好奇心",
    "蟹座": "心の安心",
    "獅子座": "情熱",
    "乙女座": "観察力",
    "天秤座": "バランス感覚",
    "蠍座": "深い集中力",
    "射手座": "自由と可能性",
    "山羊座": "積み重ねる力",
    "水瓶座": "独自の発想",
    "魚座": "豊かな感性"
}


# ==================================================
# 占い文章生成
# ==================================================

def natal_compose_daily(category, data, mode):

    s = data["signs"]
    unknown = data["unknown"]

    parts = []
    sources = []

    role_index = {
        "太陽": 0,
        "月": 1,
        "水星": 2,
        "金星": 3,
        "火星": 4,
        "木星": 5,
        "土星": 6
    }

    def add(text, source):

        if not text:
            return

        if text not in parts:
            parts.append(text)

        if source not in sources:
            sources.append(source)

    def planet(name, negative=False):

        sign = s.get(name)

        if sign not in NATAL_DAILY:
            return

        index = role_index[name]
        side = 1 if negative else 0

        add(
            NATAL_DAILY[sign][index][side],
            f"{name}：{sign}"
        )

    def aspect(allowed_planets, kind):

        if unknown:
            return

        for p1, p2, angle, diff in data.get("aspects", []):

            if not {p1, p2}.issubset(
                set(allowed_planets)
            ):
                continue

            pair = frozenset([p1, p2])

            meanings = NATAL_DAILY_ASPECTS.get(pair)

            if meanings is None:
                continue

            if kind == "positive" and angle in (60,120):
                index = 0

            elif kind == "negative" and angle in (90,180):
                index = 1

            elif kind == "conjunction" and angle == 0:
                index = 2

            else:
                continue

            add(
                meanings[index],
                f"{p1}×{p2}：{angle}度"
            )

            # 文章に加えるアスペクトは各呼出し1件
            break

    def distribution(sides):

        if unknown:
            return

        counts = data.get("counts", {})

        for side in sides:

            number = counts.get(side,0)

            if number >= 7:

                add(
                    NATAL_DAILY_DISTRIBUTION[side],
                    f"{side}半分：{number}天体"
                )

    def first_impression():

        if unknown:
            return

        asc = data.get("asc")

        if asc in NATAL_DAILY_ASC:

            add(
                NATAL_DAILY_ASC[asc],
                f"ASC：{asc}"
            )

        # 第1ハウスの天体を優先順に確認
        for name in [
            "天王星","土星","海王星","冥王星",
            "木星","太陽","月","水星","金星","火星"
        ]:

            if data.get("houses",{}).get(name) == 1:

                add(
                    NATAL_FIRST_HOUSE[name],
                    f"{name}：第1ハウス"
                )

                break

    # ----------------------------------------------
    # 1 基本性格
    # 太陽・月・ASC・第1ハウス・関連アスペクト
    # ----------------------------------------------

    if category == "基本性格":

        sign = s.get("太陽")

        titles = NATAL_TITLES.get(
            sign,
            [
                "あなたならではの魅力",
                "外からの印象と、本当の自分",
                "自分の中にある、譲れない部分"
            ]
        )

        title = titles[NATAL_MODES.index(mode)]

        if mode == "甘口":

            first_impression()
            planet("太陽")
            planet("月")

            aspect(
                ["太陽","月","天王星"],
                "positive"
            )

        elif mode == "普通":

            first_impression()
            planet("太陽")
            planet("月")
            planet("太陽",True)

            aspect(
                ["太陽","月"],
                "conjunction"
            )

        else:

            planet("太陽",True)
            first_impression()
            planet("太陽")
            planet("月")

            aspect(
                ["太陽","月","天王星","土星"],
                "negative"
            )

    # ----------------------------------------------
    # 2 恋愛傾向
    # 金星・月・火星
    # ----------------------------------------------

    elif category == "恋愛傾向":

        sign = s.get("金星")

        sweet_title = natal_love.get(
            sign,
            ("心が惹かれる相手",)
        )[0]

        titles = [
            sweet_title,
            "好きな気持ちと、譲れない距離感",
            "恋をすると出てくる、あなたの癖"
        ]

        title = titles[NATAL_MODES.index(mode)]

        if mode == "辛口":
            planet("金星",True)
            planet("月",True)

        planet("金星")
        planet("月")

        if mode == "普通":
            planet("金星",True)

        if mode != "辛口":
            planet("火星")

        aspect(
            ["金星","火星","月","土星"],
            "negative"
            if mode == "辛口"
            else "positive"
        )

    # ----------------------------------------------
    # 3 仕事・適性
    # 水星・火星・MC・上下の分布
    # ----------------------------------------------

    elif category == "仕事・適性":

        titles = [
            "あなたらしい能力が輝く場所",
            "得意なことには、ちゃんと理由がある",
            "やる気のスイッチ、偏ってない？"
        ]

        title = titles[NATAL_MODES.index(mode)]

        if mode == "辛口":
            planet("火星",True)
            planet("水星",True)

        planet("水星")
        planet("火星")

        if not unknown:

            mc = data.get("mc")

            if mc in NATAL_SIGNS:

                add(
                    "仕事や社会の中で活かしたい持ち味は、"
                    + NATAL_SIGNS[mc][5]
                    + "です。",
                    f"MC：{mc}"
                )

        if mode == "普通":
            planet("火星",True)

        distribution(["上","下"])

    # ----------------------------------------------
    # 4 人間関係
    # 水星・月・金星・左右の分布
    # ----------------------------------------------

    elif category == "人間関係":

        titles = [
            "あなたらしい、人との心地よい関係",
            "人との距離感にも、自分らしさ",
            "その本音、相手に伝わっている？"
        ]

        title = titles[NATAL_MODES.index(mode)]

        if mode == "辛口":
            planet("水星",True)
            planet("月",True)

        planet("水星")
        planet("月")

        if mode == "普通":
            planet("水星",True)

        distribution(["左","右"])

        aspect(
            ["水星","月","天王星","土星","海王星"],
            "negative"
            if mode == "辛口"
            else "positive"
        )

    # ----------------------------------------------
    # 5 自分の強み
    # 太陽・水星・火星・調和のアスペクト
    # ----------------------------------------------

    elif category == "自分の強み":

        keyword = NATAL_DAILY_KEYWORDS.get(
            s.get("太陽"),
            "自分らしさ"
        )

        titles = [
            f"あなたの魅力は、その{keyword}",
            "自分では普通。でも、それが強み。",
            f"その{keyword}、使いこなせてる？"
        ]

        title = titles[NATAL_MODES.index(mode)]

        if mode == "辛口":
            planet("火星",True)

        planet("太陽")
        planet("水星")
        planet("火星")

        aspect(
            [
                "太陽","月","水星","金星","火星",
                "木星","土星","天王星","海王星","冥王星"
            ],
            "positive"
        )

        balance = natal_balance(data)

        # 不確定な天体がある場合は、
        # 残りだけで過度に偏りを判定しない
        if len(s) == 10:

            element = natal_dominant(
                balance["elements"],0.4
            )

            element_text = {
                "火":"考えるだけで終わらず、行動に移す情熱も持ち味です。",
                "土":"理想だけでなく、現実的に形にしていく力も持ち味です。",
                "風":"情報や考え方をつなぎ、新しい視点を見つける力も持ち味です。",
                "水":"言葉だけでは伝わらない気持ちを感じ取る感性も持ち味です。"
            }

            if element:

                add(
                    element_text[element],
                    f"4元素：{balance['elements']}"
                )

    # ----------------------------------------------
    # 6 苦手なこと・課題
    # 土星・火星・葛藤のアスペクト
    # ----------------------------------------------

    elif category == "苦手なこと・課題":

        titles = [
            "苦手の中に隠れている成長の種",
            "いつもの癖には、理由がある",
            "自分で自分を疲れさせてない？"
        ]

        title = titles[NATAL_MODES.index(mode)]

        if mode == "甘口":

            planet("土星")
            planet("土星",True)

        elif mode == "普通":

            planet("土星",True)
            planet("火星",True)
            planet("土星")

        else:

            planet("土星",True)
            planet("火星",True)

        aspect(
            [
                "太陽","月","水星","金星","火星",
                "木星","土星","天王星","海王星","冥王星"
            ],
            "negative"
        )

        if mode == "辛口":
            planet("土星")

    # ----------------------------------------------
    # 7 才能・可能性
    # 木星・水星・木星のハウス
    # ----------------------------------------------

    elif category == "才能・可能性":

        keyword = NATAL_DAILY_KEYWORDS.get(
            s.get("木星"),
            "新しい可能性"
        )

        titles = [
            f"世界を広げる、あなたの{keyword}",
            "まだ知らない、もう一人の自分",
            "可能性を持っているだけで満足してない？"
        ]

        title = titles[NATAL_MODES.index(mode)]

        if mode == "辛口":
            planet("木星",True)

        planet("木星")
        planet("水星")

        if not unknown:

            house = data.get("houses",{}).get("木星")

            if house in NATAL_HOUSE_AREAS:

                add(
                    "特に、"
                    + NATAL_HOUSE_AREAS[house]
                    + "に関わる経験が、成長のきっかけになります。",
                    f"木星：第{house}ハウス"
                )

        if mode == "普通":
            planet("木星",True)

        aspect(
            ["木星","土星","水星","天王星"],
            "negative"
            if mode == "辛口"
            else "positive"
        )

    else:

        raise ValueError(
            "未対応の占い項目です：" + category
        )

    # 確定した配置が不足する場合
    if not parts:

        title = "出生時刻について"

        parts = [
            "関連する天体配置を確定できないため、"
            "詳しい解釈を控えています。"
        ]

    # 根拠のある文章だけを使用する
    body = "".join(parts)

    return title, body, sources


# ==================================================
# 既存の文章生成機能のみ置き換える
# 画面・ボタン・計算処理は変更しない
# ==================================================

def natal_compose(category, facts, data, mode):

    title, body, sources = natal_compose_daily(
        category,
        data,
        mode
    )

    return title, body


print("natal 日常・本音・ギャップ版：追加完了")


# === Original notebook cell 19 ===
#@title natal プルダウンの表示位置修正

dropdown_scroll_js = """
() => {

    function adjustDropdown(field, selectedValue) {

        const options = Array.from(
            field.querySelectorAll('[role="option"], li')
        ).filter(el => el.getClientRects().length > 0);

        const selected = options.find(el =>
            el.textContent.trim() === selectedValue
        );

        if (!selected) return false;

        let parent = selected.parentElement;

        while (parent && field.contains(parent)) {

            if (parent.scrollHeight > parent.clientHeight + 2) {

                const itemRect =
                    selected.getBoundingClientRect();

                const parentRect =
                    parent.getBoundingClientRect();

                parent.scrollTop +=
                    itemRect.top - parentRect.top;

                return true;
            }

            parent = parent.parentElement;
        }

        return false;
    }

    document.addEventListener("pointerdown", event => {

        const field = event.target.closest(".natal-field");

        if (!field) return;

        const input = field.querySelector("input");

        if (!input) return;

        const value = input.value.trim();

        // 年・月・日・時・分だけを対象とする
        if (!/^\\d+$/.test(value)) return;

        // すでに開いているリストは操作しない
        if (field.querySelector('[role="option"], li')) return;

        let attempts = 0;

        function updatePosition() {

            attempts++;

            if (adjustDropdown(field, value)) return;

            if (attempts < 30) {
                setTimeout(updatePosition, 30);
            }
        }

        setTimeout(updatePosition, 50);

    }, true);

}
"""

print("プルダウンの表示位置修正：追加完了")

# === Original notebook cell 20 ===

#@title natal ホロスコープの特徴を優先する占い生成

from collections import Counter

# ==================================================
# 1. 天体の偏りに対応する文章
# ==================================================

NATAL_HEMISPHERE_TEXT = {

    "左": {
        "titles": [
            "自分の手で、自分の人生を動かす人",
            "人に任せるくらいなら、自分でやりたい。",
            "何でも自分でやろうとしてない？"
        ],
        "甘口": (
            "誰かが決めてくれるのを待つより、"
            "自分で考えて動き始めることが得意。"
            "自分の意思で人生を切り開いていく人です。"
        ),
        "普通": (
            "人に相談することはあっても、"
            "最後は自分で決めたい。"
            "誰かに方向を決めてもらうより、"
            "自分の意思で物事を動かしたい人です。"
        ),
        "辛口": (
            "人に任せるより、自分でやったほうが早い。"
            "そんなふうに考えて、"
            "気づけば何でも自分で引き受けていませんか？"
            "自分で決めたい気持ちが強いタイプです。"
        )
    },

    "右": {
        "titles": [
            "出会いが、あなたの世界を広げる",
            "一人では見つからない答えがある。",
            "人のペースに合わせすぎてない？"
        ],
        "甘口": (
            "人との出会いから新しい可能性を見つける人。"
            "誰かと話したり、一緒に取り組んだりする中で、"
            "自分でも知らなかった力が引き出されます。"
        ),
        "普通": (
            "一人で考えているときより、"
            "誰かと話しているときに答えが見つかることも。"
            "人や環境との関わりが、"
            "次の行動を決めるきっかけになります。"
        ),
        "辛口": (
            "周囲の動きが気になって、"
            "自分から決めるタイミングを逃すことも。"
            "人との関わりを大切にする分、"
            "相手のペースに影響されていないか意識したいところ。"
        )
    },

    "上": {
        "titles": [
            "外の世界で、自分の可能性を広げる",
            "自分の力を、もっと広い世界で試したい。",
            "外の世界に意識を向けすぎてない？"
        ],
        "甘口": (
            "仕事や社会との関わりを通じて、"
            "自分の世界を広げていく人。"
            "外の世界で経験を重ねることが、"
            "新しい可能性を見つけるきっかけになります。"
        ),
        "普通": (
            "自分の中だけで完結するより、"
            "外の世界で力を試したいタイプ。"
            "仕事や社会との関わりが、"
            "自分の方向性を考えるうえで大切になります。"
        ),
        "辛口": (
            "外での活動に意識が向きすぎて、"
            "自分自身の生活が後回しになることも。"
            "社会との関わりだけでなく、"
            "身近な暮らしにも目を向けたいところです。"
        )
    },

    "下": {
        "titles": [
            "自分だけの大切な世界を育てる人",
            "外の世界より、まず自分の居場所。",
            "居心地のよさに甘えてない？"
        ],
        "甘口": (
            "身近な暮らしや心の充実を大切にする人。"
            "自分の土台がしっかり整うことで、"
            "外の世界にも自然と力を向けられます。"
        ),
        "普通": (
            "外でどんなに活動していても、"
            "自分の生活や心が満たされることは大切。"
            "身近な環境を整えることが、"
            "次の行動へのエネルギーになります。"
        ),
        "辛口": (
            "自分の世界が心地よいほど、"
            "外へ踏み出すきっかけを逃すことも。"
            "安心できる場所を大切にしながら、"
            "外の世界にも意識を向けたいところです。"
        )
    }
}


# ==================================================
# 2. 占い項目ごとの関連性
# 関係のない特徴を無理に文章へ入れない
# ==================================================

NATAL_CATEGORY_PLANETS = {
    "基本性格": [
        "太陽","月","天王星","土星",
        "海王星","冥王星"
    ],
    "恋愛傾向": [
        "金星","月","火星","土星","海王星"
    ],
    "仕事・適性": [
        "水星","火星","太陽","土星","木星"
    ],
    "人間関係": [
        "水星","金星","月","天王星"
    ],
    "自分の強み": [
        "太陽","水星","火星","木星",
        "土星","天王星","冥王星"
    ],
    "苦手なこと・課題": [
        "土星","火星","月","太陽",
        "海王星","冥王星"
    ],
    "才能・可能性": [
        "木星","水星","天王星",
        "海王星","太陽","冥王星"
    ]
}

NATAL_HOUSE_CATEGORIES = {
    1: ["基本性格","自分の強み"],
    2: ["基本性格","仕事・適性"],
    3: ["人間関係","才能・可能性"],
    4: ["基本性格"],
    5: ["恋愛傾向","才能・可能性"],
    6: ["仕事・適性","苦手なこと・課題"],
    7: ["恋愛傾向","人間関係"],
    8: ["恋愛傾向","苦手なこと・課題"],
    9: ["才能・可能性"],
    10: ["仕事・適性","才能・可能性"],
    11: ["人間関係","才能・可能性"],
    12: ["基本性格","苦手なこと・課題"]
}


# ==================================================
# 3. ホロスコープ全体の特徴と重要度を判定
# ==================================================

def natal_rank_features(data, category):

    features = []

    s = data["signs"]
    unknown = data["unknown"]

    related = set(
        NATAL_CATEGORY_PLANETS[category]
    )

    personal = {
        "太陽","月","水星","金星","火星"
    }

    def register(kind, score, value, source):

        features.append({
            "kind": kind,
            "score": score,
            "value": value,
            "source": source
        })

    # ----------------------------------------------
    # A. 天体の上下左右の偏り
    # ----------------------------------------------

    if not unknown:

        for side, count in data["counts"].items():

            if count < 7:
                continue

            # 基本性格には全方向の偏りを反映
            # 他の項目は関連する方向を優先

            allowed = (
                category == "基本性格"

                or (
                    category in [
                        "仕事・適性",
                        "才能・可能性"
                    ]
                    and side in ["上","下"]
                )

                or (
                    category == "人間関係"
                    and side in ["左","右"]
                )

                or category in [
                    "自分の強み",
                    "苦手なこと・課題"
                ]
            )

            if not allowed:
                continue

            scores = {
                7: 65,
                8: 90,
                9: 110,
                10: 125
            }

            score = scores.get(count,65)

            register(
                "hemisphere",
                score,
                side,
                f"{side}半分：{count}/10天体"
            )

    # ----------------------------------------------
    # B. 特定の星座への天体集中
    # ----------------------------------------------

    sign_counts = Counter(s.values())

    for sign, count in sign_counts.items():

        if count < 3:
            continue

        members = [
            p for p, sg in s.items()
            if sg == sign
        ]

        # 世代天体だけの集中は
        # 個人の性格の主役にしない
        personal_count = len(
            set(members) & personal
        )

        if personal_count < 2:
            continue

        if not set(members) & related:
            continue

        score = 70 + count * 6

        register(
            "sign_cluster",
            score,
            sign,
            f"{sign}に{count}天体："
            + "・".join(members)
        )

    # ----------------------------------------------
    # C. 特定のハウスへの集中
    # ----------------------------------------------

    if not unknown:

        house_counts = Counter(
            data["houses"].values()
        )

        for house, count in house_counts.items():

            if count < 3:
                continue

            if category not in (
                NATAL_HOUSE_CATEGORIES.get(
                    house,[]
                )
            ):
                continue

            members = [
                p for p,h in data["houses"].items()
                if h == house
            ]

            if not set(members) & personal:
                continue

            score = 68 + count * 6

            register(
                "house_cluster",
                score,
                house,
                f"第{house}ハウスに{count}天体："
                + "・".join(members)
            )

    # ----------------------------------------------
    # D. 特徴的なアスペクト
    # ----------------------------------------------

    if not unknown:

        for p1,p2,angle,diff in data["aspects"]:

            pair = frozenset([p1,p2])

            if pair not in NATAL_DAILY_ASPECTS:
                continue

            if not pair.issubset(related):
                continue

            # 個人天体との関係を重視
            if not pair & personal:
                continue

            if category == "自分の強み":
                if angle not in (60,120):
                    continue

            if category == "苦手なこと・課題":
                if angle not in (90,180):
                    continue

            # 正確な角度に近いほど優先
            score = 67 + max(
                0, 14 - float(diff)*3
            )

            if pair == frozenset(["太陽","月"]):
                score += 8

            if angle in (0,90,180):
                score += 5

            register(
                "aspect",
                score,
                (p1,p2,angle,diff),
                f"{p1}×{p2}：{angle}度"
                f"（オーブ{diff:.2f}度）"
            )

    # ----------------------------------------------
    # E. 基本となる天体の解釈
    # ----------------------------------------------

    role_index = {
        "太陽":0,
        "月":1,
        "水星":2,
        "金星":3,
        "火星":4,
        "木星":5,
        "土星":6
    }

    primary_roles = {
        "基本性格":["太陽","月"],
        "恋愛傾向":["金星","月","火星"],
        "仕事・適性":["水星","火星"],
        "人間関係":["水星","月","金星"],
        "自分の強み":["太陽","水星","火星"],
        "苦手なこと・課題":["土星","火星"],
        "才能・可能性":["木星","水星"]
    }

    for i, planet in enumerate(
        primary_roles[category]
    ):

        sign = s.get(planet)

        if sign not in NATAL_DAILY:
            continue

        register(
            "planet",
            60-i*4,
            (
                planet,
                sign,
                role_index[planet]
            ),
            f"{planet}：{sign}"
        )

    # ----------------------------------------------
    # F. 4元素・3区分・2区分のバランス
    # 全10天体の星座が確定した場合のみ
    # ----------------------------------------------

    if len(s) == 10:

        balance = natal_balance(data)

        if category in [
            "基本性格",
            "自分の強み"
        ]:

            element = natal_dominant(
                balance["elements"],0.5
            )

            if element:

                register(
                    "element",
                    64,
                    element,
                    f"4元素：{balance['elements']}"
                )

        if category in [
            "基本性格",
            "仕事・適性",
            "自分の強み",
            "苦手なこと・課題"
        ]:

            modality = natal_dominant(
                balance["modalities"],0.6
            )

            if modality:

                register(
                    "modality",
                    64,
                    modality,
                    f"3区分：{balance['modalities']}"
                )

        if category in [
            "基本性格",
            "人間関係"
        ]:

            polarity = natal_dominant(
                balance["polarities"],0.8
            )

            if polarity:

                register(
                    "polarity",
                    64,
                    polarity,
                    f"2区分：{balance['polarities']}"
                )

    # 重要度の高い順番
    # 甘口・普通・辛口共通
    features.sort(
        key=lambda v:v["score"],
        reverse=True
    )

    return features


# ==================================================
# 4. 判定した特徴を文章へ変換
# ==================================================

NATAL_FEATURE_BALANCE = {

    "element": {

        "火": (
            "考えているだけでは物足りない。"
            "実際に行動することで気持ちが動く人です。"
        ),

        "土": (
            "理想を語るだけでなく、"
            "実際に使える形にすることを重視します。"
        ),

        "風": (
            "新しい知識や考え方に触れると、"
            "次のアイデアが浮かびやすいタイプです。"
        ),

        "水": (
            "言葉にされていない気持ちや、"
            "その場の雰囲気も大切にします。"
        )
    },

    "modality": {

        "活動": (
            "誰かが始めるのを待つより、"
            "自分からきっかけを作りたいタイプ。"
        ),

        "不動": (
            "一度納得したことは簡単には変えない。"
            "粘り強さとこだわりを持つ人です。"
        ),

        "柔軟": (
            "状況が変わったときには、"
            "その場に合った方法を考え直せる人です。"
        )
    },

    "polarity": {

        "陽": (
            "考えていることを外に出したり、"
            "人や物事に働きかけたりすることで、"
            "自分の世界が広がります。"
        ),

        "陰": (
            "すぐに外へ表現するより、"
            "まず自分の中でじっくり受け止める人です。"
        )
    }
}


def natal_feature_text(feature, mode, category):

    kind = feature["kind"]
    value = feature["value"]

    # 天体の偏り
    if kind == "hemisphere":

        return NATAL_HEMISPHERE_TEXT[value][mode]

    # 星座の集中
    if kind == "sign_cluster":

        trait = NATAL_SIGNS[value]

        if mode == "甘口":

            return (
                f"全体を通して際立つのは、"
                f"{trait[5]}。"
                "さまざまな場面で、"
                "この個性が発揮されます。"
            )

        if mode == "辛口":

            return (
                f"{trait[6]}ことも。"
                "その性質が強く出る場面では、"
                "自分のこだわりを振り返りたいところ。"
            )

        return (
            f"{trait[5]}が持ち味。"
            f"ただ、{trait[6]}一面もあります。"
        )

    # ハウスの集中
    if kind == "house_cluster":

        area = NATAL_HOUSE_AREAS[value]

        texts = {
            "甘口":(
                f"{area}に関わる経験が、"
                "あなたの個性を発揮する"
                "大切な舞台になります。"
            ),
            "普通":(
                f"{area}が、"
                "あなたにとって重要なテーマ。"
                "自然と意識が向きやすい分野です。"
            ),
            "辛口":(
                f"{area}に意識が集中しやすい人。"
                "その分、ほかのことが"
                "後回しになっていないかも意識したいところ。"
            )
        }

        return texts[mode]

    # アスペクト
    if kind == "aspect":

        p1,p2,angle,diff = value

        texts = NATAL_DAILY_ASPECTS[
            frozenset([p1,p2])
        ]

        # モードによって角度の意味を変えない
        if angle in (60,120):
            return texts[0]

        if angle in (90,180):
            return texts[1]

        return texts[2]

    # 個別の天体
    if kind == "planet":

        planet, sign, index = value

        positive,negative = (
            NATAL_DAILY[sign][index]
        )

        if category == "苦手なこと・課題":

            if mode == "辛口":
                return negative

            return negative + positive

        if mode == "甘口":
            return positive

        if mode == "辛口":
            return negative

        return positive

    # 全体バランス

    if kind in NATAL_FEATURE_BALANCE:

        return (
            NATAL_FEATURE_BALANCE[kind]
            .get(value,"")
        )

    return ""


# ==================================================
# 5. 最も特徴的な配置をキャッチコピーにする
# ==================================================

def natal_feature_title(feature, category, mode):

    kind = feature["kind"]
    value = feature["value"]

    index = NATAL_MODES.index(mode)

    if kind == "hemisphere":

        return (
            NATAL_HEMISPHERE_TEXT[value]
            ["titles"][index]
        )

    if kind == "sign_cluster":

        return NATAL_TITLES[value][index]

    if kind == "planet":

        planet,sign,role = value

        if category == "基本性格":

            return NATAL_TITLES[sign][index]

        keyword = NATAL_DAILY_KEYWORDS[sign]

        titles = {
            "恋愛傾向":[
                "あなたの心が惹かれるもの",
                "好きになる理由、離れたくなる理由",
                "恋愛にも、自分なりのこだわり"
            ],
            "仕事・適性":[
                f"仕事で輝く、あなたの{keyword}",
                f"仕事にも表れる、{keyword}",
                f"その{keyword}、仕事で強く出すぎてない？"
            ],
            "人間関係":[
                "あなたらしい人との関わり方",
                "人との距離感にも、自分らしさ",
                "その接し方、相手にはどう見える？"
            ],
            "自分の強み":[
                f"あなたの魅力は、その{keyword}",
                f"意外と気づかない、自分の{keyword}",
                f"その{keyword}、使い方にもこだわって"
            ],
            "苦手なこと・課題":[
                "苦手の中にある成長のヒント",
                "いつもの癖には理由がある。",
                "そのこだわり、自分を疲れさせてない？"
            ],
            "才能・可能性":[
                f"世界を広げる、あなたの{keyword}",
                f"{keyword}が開く、新しい世界",
                "可能性だけで終わらせない。"
            ]
        }

        if category == "恋愛傾向":
            if planet == "金星":
                if sign in natal_love:
                    titles[category][0] = (
                        natal_love[sign][0]
                    )

        return titles[category][index]

    if kind == "house_cluster":

        area = NATAL_HOUSE_AREAS[value]

        return [
            f"輝く場所は、{area}",
            f"自然と意識が向く、{area}",
            "そこに意識を集中させすぎてない？"
        ][index]

    if kind == "aspect":

        p1,p2,angle,diff = value

        a = NATAL_PLANET_MEANINGS[p1]
        b = NATAL_PLANET_MEANINGS[p2]

        if angle in (90,180):

            return [
                f"{a}と{b}、両方があなたの個性",
                f"{a}と{b}の間で揺れる自分",
                "どちらの気持ちを優先する？"
            ][index]

        return [
            f"{a}と{b}が生み出す魅力",
            f"{a}と{b}がつながるとき",
            "その持ち味、うまく使えてる？"
        ][index]

    labels = {
        "火":"行動する情熱",
        "土":"現実に形にする力",
        "風":"自由な発想",
        "水":"豊かな感受性",
        "活動":"自分から動く力",
        "不動":"譲れないこだわり",
        "柔軟":"変化に対応する力",
        "陽":"外へ向かう意識",
        "陰":"内面の豊かさ"
    }

    word = labels.get(
        value,"あなたの個性"
    )

    return [
        f"あなたの魅力、{word}",
        f"自然と表れる、{word}",
        f"その{word}、どう活かす？"
    ][index]


# ==================================================
# 6. 特徴を総合して人物像を描く
# ==================================================

def natal_compose_priority(category,data,mode):

    ranked = natal_rank_features(
        data,category
    )

    if not ranked:

        return (
            "出生時刻について",
            "確定できる天体配置が不足しているため、"
            "詳しい解釈を控えています。",
            []
        )

    main = ranked[0]

    title = natal_feature_title(
        main,category,mode
    )

    paragraphs = []
    sources = []
    used_features = set()

    def add(text, source):

        if text and text not in paragraphs:

            paragraphs.append(text)

            if source not in sources:
                sources.append(source)

    def use(feature):

        key = (
            feature["kind"],
            str(feature["value"])
        )

        if key in used_features:
            return

        used_features.add(key)

        add(
            natal_feature_text(
                feature,mode,category
            ),
            feature["source"]
        )

    # 最も特徴的な配置を文章の主役にする
    use(main)

    s = data["signs"]

    # ----------------------------------------------
    # 基本性格では外面・生き方・内面を補足
    # ----------------------------------------------

    if category == "基本性格":

        if not data["unknown"]:

            asc = data.get("asc")

            if asc in NATAL_ASC:

                add(
                    f"周囲からは{NATAL_ASC[asc]}"
                    "という印象を持たれやすい人。",
                    f"ASC：{asc}"
                )

            if data["houses"].get("天王星") == 1:

                add(
                    "どこか普通ではない、"
                    "型にはまらない雰囲気もあります。",
                    "天王星：第1ハウス"
                )

        # 太陽と月を基本性格の補足に使用

        for feature in ranked:

            if feature["kind"] == "planet":

                use(feature)

        # 左への集中＋乙女座
        # 実際に両方の条件を満たす場合のみ

        if (
            not data["unknown"]
            and data["counts"].get("左",0) >= 8
            and s.get("太陽") == "乙女座"
        ):

            combined = {
                "甘口":(
                    "小さな改善点にも気づき、"
                    "それを自分の手で形にできる人です。"
                ),
                "普通":(
                    "人のやり方を見ていると、"
                    "「自分でやったほうが早いかも」"
                    "と思うことも。"
                    "気づいたことを放っておけません。"
                ),
                "辛口":(
                    "細かなところまで気づくうえに、"
                    "自分でどうにかしたくなる。"
                    "つい仕事を抱え込みすぎていませんか？"
                )
            }

            # 同じ内容の太陽単独解釈を
            # 組み合わせた文章で置き換える

            sun_text = NATAL_DAILY[
                "乙女座"
            ][0][1 if mode=="辛口" else 0]

            if sun_text in paragraphs:
                paragraphs.remove(sun_text)

            add(
                combined[mode],
                "複合解釈：太陽・乙女座"
                f"＋左半分{data['counts']['左']}天体"
            )

        # 射手座ASCと乙女座太陽の対比

        if (
            not data["unknown"]
            and data.get("asc") == "射手座"
            and s.get("太陽") == "乙女座"
        ):

            contrast = (
                "明るくおおらかに見えて、"
                "実は細かな違いにもよく気づく人。"
            )

            appearance = (
                f"周囲からは{NATAL_ASC['射手座']}"
                "という印象を持たれやすい人。"
            )

            if appearance in paragraphs:
                position = paragraphs.index(
                    appearance
                )
                paragraphs[position] = contrast

                sources.append(
                    "複合解釈：ASC・射手座"
                    "＋太陽・乙女座"
                )

    # ----------------------------------------------
    # 他の6項目も特徴と個別天体を組み合わせる
    # ----------------------------------------------

    else:

        for feature in ranked[1:]:

            if len("".join(paragraphs)) >= 175:
                break

            if feature["kind"] == "planet":
                use(feature)

        # MCは仕事の方向性の補足

        if (
            category == "仕事・適性"
            and not data["unknown"]
            and data.get("mc") in NATAL_SIGNS
            and len("".join(paragraphs)) < 160
        ):

            mc = data["mc"]

            add(
                "社会の中で活かしたい持ち味は、"
                + NATAL_SIGNS[mc][5]
                + "です。",
                f"MC：{mc}"
            )

        # 木星のハウスは可能性を伸ばす場面

        if (
            category == "才能・可能性"
            and not data["unknown"]
            and len("".join(paragraphs)) < 160
        ):

            house = data["houses"].get("木星")

            if house in NATAL_HOUSE_AREAS:

                add(
                    "特に、"
                    + NATAL_HOUSE_AREAS[house]
                    + "に関わる経験が、"
                    "新しい可能性につながります。",
                    f"木星：第{house}ハウス"
                )

    # ----------------------------------------------
    # 特徴的な補足材料を追加
    # ----------------------------------------------

    for feature in ranked[1:]:

        if len("".join(paragraphs)) >= 175:
            break

        if feature["kind"] == "planet":
            continue

        if feature["score"] >= 64:

            use(feature)

    # 普通モードの基本性格には
    # 長所だけでなく課題も反映する

    if (
        category == "基本性格"
        and mode == "普通"
        and s.get("太陽") in NATAL_DAILY
        and len("".join(paragraphs)) < 205
    ):

        sign = s["太陽"]

        add(
            NATAL_DAILY[sign][0][1],
            f"太陽：{sign}"
        )

    # ----------------------------------------------
    # 見出しと本文の重複を除去
    # ----------------------------------------------

    cleaned = []

    for paragraph in paragraphs:

        if paragraph.startswith(title):

            paragraph = (
                paragraph[len(title):]
                .lstrip("。 、")
            )

        if paragraph and paragraph not in cleaned:

            cleaned.append(paragraph)

    # ----------------------------------------------
    # 2〜3段落に整理
    # 文の途中では切らない
    # ----------------------------------------------

    blocks = []
    current = ""

    for paragraph in cleaned:

        if len(current) >= 65 and len(blocks)<2:

            blocks.append(current)
            current = ""

        current += paragraph

    if current:
        blocks.append(current)

    body = "\n\n".join(blocks)

    return title,body,sources


# ==================================================
# 7. 既存の文章生成機能のみ差し替え
# ==================================================

def natal_compose(category,facts,data,mode):

    title,body,sources = (
        natal_compose_priority(
            category,data,mode
        )
    )

    return title,body


# 段落の改行だけを画面に反映
# その他のデザインは維持

css += """
.natal-reading-body {
    white-space: pre-line !important;
}
"""

print("ホロスコープ特徴優先型の文章生成：追加完了")


# === Original notebook cell 21 ===
#@title natal 占い文章の重複修正・完成版

# 特徴の優先順位を判定する既存関数を保持
if "_natal_rank_before_final" not in globals():
    _natal_rank_before_final = natal_rank_features

# 基本性格以外は項目固有の解釈を優先
def natal_rank_features(data, category):

    features = [
        dict(f) for f in
        _natal_rank_before_final(data, category)
    ]

    if category != "基本性格":

        features = [
            f for f in features
            if f["kind"] != "hemisphere"
        ]

        for f in features:

            if f["kind"] == "planet":
                f["score"] += 40

    features.sort(
        key=lambda f: f["score"],
        reverse=True
    )

    return features


# 項目別のキャッチコピー
NATAL_FINAL_TITLES = {

    "恋愛傾向": [
        "心が惹かれる、あなたらしい恋",
        "好きになる理由、心地よい距離感。",
        "恋愛にも譲れないこだわり"
    ],

    "仕事・適性": [
        "あなたの力が輝く働き方",
        "仕事に表れる、あなたの持ち味。",
        "仕事の進め方に隠れた落とし穴"
    ],

    "人間関係": [
        "あなたらしい人とのつながり",
        "人との距離感にも、自分らしさ。",
        "その接し方、相手にはどう見える？"
    ],

    "自分の強み": [
        "自然と発揮している、あなたの魅力",
        "自分では気づきにくい、確かな強み。",
        "その強み、使い方次第かも"
    ],

    "苦手なこと・課題": [
        "もっと自分らしく生きるために",
        "つい繰り返してしまう心の癖。",
        "そのこだわり、自分を疲れさせてない？"
    ],

    "才能・可能性": [
        "まだ知らない、自分の可能性",
        "これから伸ばしていきたい才能。",
        "可能性だけで終わらせない。"
    ]
}

# 既存の文章生成を保持
if "_natal_compose_before_final" not in globals():
    _natal_compose_before_final = natal_compose_priority


def natal_compose(category, facts, data, mode):

    title, body, sources = (
        _natal_compose_before_final(
            category, data, mode
        )
    )

    if category in NATAL_FINAL_TITLES:

        title = NATAL_FINAL_TITLES[
            category
        ][NATAL_MODES.index(mode)]

    return title, body


# 全7項目の文章重複を整理
import re

def natal_all_readings(data):

    facts = natal_interpret(data)

    readings = {
        category: {}
        for category in NATAL_CATEGORIES
    }

    for mode in NATAL_MODES:

        used_sentences = set()

        for category in NATAL_CATEGORIES:

            title, body = natal_compose(
                category, facts, data, mode
            )

            sentences = re.findall(
                r"[^。！？\n]+[。！？]?",
                body
            )

            unique = []

            for sentence in sentences:

                sentence = sentence.strip()

                if not sentence:
                    continue

                key = sentence.rstrip("。！？")

                if key in used_sentences:
                    continue

                if key == title.rstrip("。！？"):
                    continue

                used_sentences.add(key)
                unique.append(sentence)

            if unique:
                body = "\n\n".join(
                    "".join(unique[i:i+2])
                    for i in range(0,len(unique),2)
                )

            readings[category][mode] = {
                "title": title,
                "body": body
            }

    return readings, facts


print("natal 完成版：修正完了")

# === Original notebook cell 22 ===
css += """
:root {
  color-scheme: light !important;
}

html, body {
  background: #F7F4EE !important;
  color: #302E2B !important;
  color-scheme: light !important;
}

.gradio-container,
.gradio-container * {
  color-scheme: light !important;
}

.gradio-container {
  background: #F7F4EE !important;
  color: #302E2B !important;
}

/* ラベル */
label, .gr-form, .gr-box, .gr-block, .gr-markdown, .gradio-container p, .gradio-container span, .gradio-container div {
  color: #302E2B !important;
}

/* 入力欄 */
input, textarea, select {
  background: #FFFDF9 !important;
  color: #302E2B !important;
  border: 1px solid #D8D1C6 !important;
  -webkit-text-fill-color: #302E2B !important;
  opacity: 1 !important;
}

/* プルダウンを開いた中 */
option {
  background: #FFFDF9 !important;
  color: #302E2B !important;
}

/* プレースホルダ */
input::placeholder,
textarea::placeholder {
  color: #8A847A !important;
  -webkit-text-fill-color: #8A847A !important;
}

/* ボタン */
button {
  color: #302E2B !important;
}

/* チェックボックス横の文字 */
input[type="checkbox"] + label,
.gradio-container .gr-checkbox label {
  color: #302E2B !important;
}
"""

# === Original notebook cell 23 ===

#@title natal スマホ・PC入力画面のレイアウト修正

css += """

/* =========================================
   ライトモード・ダークモード共通
   ========================================= */

:root {
    color-scheme: light !important;
}

html, body, .gradio-container {
    background: #EAE3D8 !important;
    color: #302E2B !important;
    color-scheme: light !important;
}

.natal-form {
    width: 100% !important;
    max-width: 400px !important;
    min-width: 0 !important;
    margin: 30px auto !important;
    padding: 0 8px !important;
    box-sizing: border-box !important;
    gap: 24px !important;
}

/* =========================================
   入力欄全体の配置
   ========================================= */

.natal-input-row {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    align-items: center !important;
    justify-content: flex-start !important;
    width: 100% !important;
    min-width: 0 !important;
    gap: 8px !important;
}

.natal-label {
    flex: 0 0 72px !important;
    width: 72px !important;
    min-width: 72px !important;
    max-width: 72px !important;
    white-space: nowrap !important;
    padding: 0 !important;
}

.natal-label * {
    white-space: nowrap !important;
    word-break: keep-all !important;
    overflow-wrap: normal !important;
    font-size: 14px !important;
    color: #302E2B !important;
}

/* =========================================
   プルダウン共通設定
   ========================================= */

.natal-field {
    min-width: 0 !important;
    padding: 0 !important;
    margin: 0 !important;
    background: transparent !important;
}

.natal-field > label {
    width: 100% !important;
    min-width: 0 !important;
    padding: 0 !important;
}

.natal-field .wrap,
.natal-field .secondary-wrap {
    width: 100% !important;
    min-width: 0 !important;
    padding: 0 !important;
    background: #F7F4EE !important;
    border: none !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    box-sizing: border-box !important;
}

.natal-field input {
    width: 100% !important;
    min-width: 0 !important;
    height: 36px !important;
    padding: 0 20px 0 7px !important;
    margin: 0 !important;
    font-size: 16px !important;
    font-weight: normal !important;
    text-align: left !important;
    white-space: nowrap !important;
    color: #302E2B !important;
    -webkit-text-fill-color: #302E2B !important;
    background: #F7F4EE !important;
    border: none !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    box-sizing: border-box !important;
}

.natal-field .wrap {
    position: relative !important;
}

.natal-field .dropdown-arrow,
.natal-field .dropdown-icon {
    position: absolute !important;
    right: 4px !important;
    top: 50% !important;
    transform: translateY(-50%) !important;
    width: 12px !important;
    color: #48566B !important;
}

/* =========================================
   生年月日：年・月・日
   ========================================= */

.natal-input-row:has(
    > .natal-field:nth-child(4)
):not(:has(.natal-unknown))
> .natal-field:nth-child(2) {
    flex: 1.65 1 0 !important;
    min-width: 78px !important;
}

.natal-input-row:has(
    > .natal-field:nth-child(4)
):not(:has(.natal-unknown))
> .natal-field:nth-child(3),

.natal-input-row:has(
    > .natal-field:nth-child(4)
):not(:has(.natal-unknown))
> .natal-field:nth-child(4) {
    flex: 1 1 0 !important;
    min-width: 45px !important;
}

/* =========================================
   出生時刻：時・分・時刻不明
   ========================================= */

.natal-input-row:has(.natal-unknown)
> .natal-field {
    flex: 1 1 0 !important;
    min-width: 45px !important;
}

.natal-unknown {
    flex: 0 0 82px !important;
    width: 82px !important;
    min-width: 82px !important;
    max-width: 82px !important;
    padding: 0 !important;
    margin: 0 !important;
    background: transparent !important;
    border: none !important;
}

.natal-unknown label {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: flex-start !important;
    gap: 4px !important;
    padding: 0 !important;
    white-space: nowrap !important;
}

.natal-unknown span,
.natal-unknown p {
    font-size: 12px !important;
    white-space: nowrap !important;
    word-break: keep-all !important;
    overflow-wrap: normal !important;
    color: #302E2B !important;
}

.natal-unknown input[type="checkbox"] {
    width: 14px !important;
    height: 14px !important;
    min-width: 14px !important;
    flex-shrink: 0 !important;
    padding: 0 !important;
    margin: 0 !important;
    accent-color: #48566B !important;
}

/* =========================================
   出生地：残りの幅いっぱいに配置
   ========================================= */

.natal-input-row > .natal-field:only-of-type {
    flex: 1 1 0 !important;
}

/* =========================================
   プルダウン一覧の文字折り返し防止
   ========================================= */

.natal-field [role="listbox"],
.natal-field ul.options {
    min-width: max(100%, 105px) !important;
    max-height: 240px !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
    background: #F7F4EE !important;
    color: #302E2B !important;
    border-radius: 0 !important;
}

.natal-field [role="option"],
.natal-field li,
.natal-field [role="option"] *,
.natal-field li * {
    white-space: nowrap !important;
    word-break: keep-all !important;
    overflow-wrap: normal !important;
    font-size: 16px !important;
    color: #302E2B !important;
}

.natal-field [role="option"],
.natal-field li {
    min-height: 34px !important;
    box-sizing: border-box !important;
    padding: 6px 8px !important;
    line-height: 22px !important;
}

/* =========================================
   作成ボタン
   ========================================= */

.natal-create {
    width: 85% !important;
    max-width: 340px !important;
    min-width: 0 !important;
    min-height: 36px !important;
    margin: 30px auto 24px !important;
    border-radius: 0 !important;
    border: 1px solid #48566B !important;
    background: transparent !important;
    color: #48566B !important;
    font-size: 14px !important;
    white-space: nowrap !important;
}

/* 選択中の甘口・普通・辛口の文字色を維持 */

.natal-category input:checked + label,
.natal-category input:checked + label * {
    color: #F7F4EE !important;
}

/* =========================================
   スマートフォン
   ========================================= */

@media (max-width: 480px) {

    .natal-form {
        width: 100% !important;
        max-width: 360px !important;
        padding: 0 4px !important;
        gap: 20px !important;
    }

    .natal-input-row {
        gap: 5px !important;
    }

    .natal-label {
        flex: 0 0 62px !important;
        min-width: 62px !important;
        max-width: 62px !important;
        width: 62px !important;
    }

    .natal-label * {
        font-size: 13px !important;
    }

    .natal-field input {
        font-size: 16px !important;
        height: 36px !important;
        padding: 0 17px 0 5px !important;
    }

    .natal-unknown {
        flex: 0 0 76px !important;
        width: 76px !important;
        min-width: 76px !important;
        max-width: 76px !important;
    }

    .natal-create {
        width: 85% !important;
        font-size: 13px !important;
    }
}

"""

print("入力画面のレイアウト修正：完了")


# === Original notebook cell 24 ===
#@title natal 入力欄の余白・位置調整

css += """

/* 入力欄同士を分離 */
.natal-input-row {
    gap: 8px !important;
    align-items: center !important;
    background: transparent !important;
    overflow: visible !important;
}

/* 入力欄の外側 */
.natal-field {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    margin: 0 !important;
    overflow: visible !important;
}

.natal-field > label {
    background: transparent !important;
    padding: 0 !important;
}

/* 入力欄の高さと背景 */
.natal-field .wrap,
.natal-field .secondary-wrap {
    background: #F7F4EE !important;
    border-radius: 0 !important;
    min-height: 36px !important;
    box-shadow: none !important;
}

.natal-field input {
    height: 36px !important;
    min-height: 36px !important;
    font-size: 16px !important;
    padding: 0 17px 0 7px !important;
    border-radius: 0 !important;
}

/* プルダウン矢印 */
.natal-field .wrap:has(input)::after {
    content: "";
    position: absolute;
    right: 5px;
    top: 50%;
    width: 0;
    height: 0;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #48566B;
    transform: translateY(-50%);
    pointer-events: none;
}

/* 時刻不明を中央に揃える */
.natal-unknown {
    align-self: center !important;
    display: flex !important;
    justify-content: center !important;
    background: transparent !important;
}

.natal-unknown label {
    align-items: center !important;
    margin: 0 !important;
}

/* スマホ用 */
@media (max-width: 480px) {

    .natal-form {
        width: 94% !important;
        padding: 0 !important;
        gap: 20px !important;
    }

    .natal-input-row {
        gap: 7px !important;
    }

    .natal-label {
        flex: 0 0 62px !important;
    }

    .natal-field input {
        padding-left: 5px !important;
        padding-right: 15px !important;
    }

    .natal-unknown {
        flex: 0 0 76px !important;
    }
}

"""

print("入力欄の余白・位置調整：完了")

# === Original notebook cell 25 ===
#@title natal 入力欄の分離・中央揃え修正

css += """

.natal-input-row {
    gap: 0 !important;
    align-items: center !important;
    background: transparent !important;
}

/* 項目名の外枠を入力欄と同じ高さに統一 */

.natal-input-row > .natal-label {
    box-sizing: border-box !important;
    align-self: center !important;
    display: flex !important;
    align-items: center !important;
    height: 36px !important;
    min-height: 36px !important;
    padding: 0 !important;
    margin: 0 8px 0 0 !important;
    transform: none !important;
}

/* 項目名内部の余白を解除 */

.natal-label > div,
.natal-label .prose,
.natal-label p {
    margin: 0 !important;
    padding: 0 !important;
    line-height: 36px !important;
}

/* 入力欄の外枠 */

.natal-input-row > .natal-field {
    box-sizing: border-box !important;
    padding: 0 4px !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    align-self: center !important;
    height: 36px !important;
    min-height: 36px !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
}

/* 入力欄内部の余白を解除 */

.natal-field label,
.natal-field .wrap,
.natal-field .secondary-wrap {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* 入力欄の背景と高さ */

.natal-field input {
    background: #F7F4EE !important;
    height: 36px !important;
    min-height: 36px !important;
    border-radius: 0 !important;
    border: none !important;
    box-sizing: border-box !important;
}

/* 時刻不明の中央揃え */

.natal-input-row > .natal-unknown {
    align-self: center !important;
    height: 36px !important;
    min-height: 36px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    padding: 0 !important;
    margin: 0 !important;
    transform: none !important;
}

.natal-unknown label {
    display: flex !important;
    min-height: 36px !important;
    align-items: center !important;
    margin: 0 !important;
    padding: 0 !important;
}

"""

print("入力欄の分離・中央揃え修正：完了")

# === Original notebook cell 26 ===
#@title natal 新解釈エンジン v6（統合）
#@title natal 新解釈エンジン（独立版）
# 参考： https://horoscope-mimiko.net/ ; https://www.astro.com/astrowiki/en/Aspect
# 以下の行動解釈・配点・判定閾値は natal 独自の仮説。科学的性格診断ではない。
from itertools import combinations
from collections import Counter
from datetime import datetime, timedelta

V2_PLANETS = '太陽 月 水星 金星 火星 木星 土星 天王星 海王星 冥王星'.split()
V2_CATS = ['基本性格','恋愛傾向','仕事・適性','人間関係','自分の強み','苦手なこと・課題','才能・可能性']
V2_MODES = ['甘口','普通','辛口']
# ペアごとに相互作用の主題、日常での長所、摩擦時の行動を記述。
V2_PAIRS_RAW = '''太陽 月|本心と生き方|気持ちに沿って進路を選ぶ|やりたいことと心が休まることが食い違う
太陽 水星|考えと自己表現|自分の考えを言葉にする|自分の考えと自分自身を切り離しにくい
太陽 金星|自分らしさと美意識|好きなものを生活に取り入れる|好みと周囲からの評価を混同する
太陽 火星|意志と行動|目標を決めたら自分から動く|勝ち負けにこだわり必要以上に張り合う
太陽 木星|意志と成長|経験を重ねて視野を広げる|見通しを楽観しすぎて手を広げる
太陽 土星|意志と責任|目標に向けて着実に努力する|自分に課す基準が高く達成しても満足しにくい
太陽 天王星|意志と自由|既存の枠にとらわれず方法を見つける|自分で決められない状況に反発する
太陽 海王星|意志と理想|想像した世界を表現する|理想に引かれ現実の条件を見落とす
太陽 冥王星|意志と変革|難しい問題にも深く取り組む|納得できるまで物事を手放せない
月 水星|感情と言葉|気持ちを言葉にして整理する|考えすぎて自分の感情が分からなくなる
月 金星|安心と愛情|居心地のよい関係を育てる|相手に好かれようとして本音を後回しにする
月 火星|感情と行動|気持ちをすぐ行動に移せる|感情が高ぶると反応が先に出る
月 木星|感情と寛容さ|人の失敗を受け止めて励ます|気分が乗ると甘やかしすぎる
月 土星|感情と自制|落ち着いて気持ちを管理する|弱音を吐くことをためらい抱え込む
月 天王星|安心と自由|環境が変わっても自分の居場所を作る|親しさを求めながら距離を取りたくなる
月 海王星|感情と想像力|言葉にならない雰囲気を受け取る|他人の気分まで自分のもののように感じる
月 冥王星|感情と深さ|人の本音を深く理解しようとする|心に残った出来事をなかなか忘れられない
水星 金星|言葉と美意識|伝え方を工夫して相手に届ける|角を立てないことを優先して本題を避ける
水星 火星|思考と行動|考えたことを手早く実行する|結論を急いで相手の説明を遮る
水星 木星|思考と探究|情報から大きな見通しを立てる|話が広がって細部の確認が抜ける
水星 土星|思考と検証|情報を整理して根拠を確かめる|間違いを恐れて何度も確認する
水星 天王星|思考と発想|別の角度から解決方法を考える|発想が飛び相手がついてこられない
水星 海王星|思考と想像力|イメージや比喩で物事を伝える|推測と確認済みの事実を混同する
水星 冥王星|思考と探究心|表面だけで納得せず原因を調べる|気になる情報をいつまでも追いかける
金星 火星|好意と欲求|好意を行動で示す|惹かれる勢いと関係を育てるペースがずれる
金星 木星|愛情と寛容さ|好きな相手に惜しまず喜びを分ける|楽しいことにお金や時間を使いすぎる
金星 土星|愛情と責任|時間をかけて信頼を積み重ねる|傷つくのを恐れて好意を隠す
金星 天王星|愛情と自由|互いの個性を尊重する関係を作る|関係が固定されると刺激を求める
金星 海王星|愛情と理想|相手の魅力や可能性を見つける|好きな相手の欠点にも目をつぶる
金星 冥王星|愛情と深い結びつき|大切な相手と深く向き合う|相手の気持ちを確かめすぎる
火星 木星|行動と拡大|新しい挑戦に勢いよく取り組む|できると思って予定を詰め込みすぎる
火星 土星|行動と規律|計画を立てて最後まで進める|進みたい気持ちと慎重さの間で足が止まる
火星 天王星|行動と改革|行き詰まりを別の方法で突破する|制限が多いと急に方向転換する
火星 海王星|行動と理想|想像や理想を実際の活動にする|目的が曖昧なまま力を使ってしまう
火星 冥王星|行動と集中力|困難な局面で粘り強く取り組む|引き際を見失い力を注ぎすぎる
木星 土星|成長と現実性|可能性を現実的な計画に落とす|拡大したい気持ちと慎重さがぶつかる
木星 天王星|成長と革新|新しい仕組みを試して視野を広げる|変化を求めて基礎固めを飛ばす
木星 海王星|成長と理想|大きな構想や創作に関心を持つ|期待が膨らみ実現条件を見落とす
木星 冥王星|成長と変革|長期的な変化に力を注ぐ|目標を大きくしすぎて余裕を失う
土星 天王星|規律と改革|既存の仕組みを現実的に改善する|変えたいことと守りたいことが衝突する
土星 海王星|規律と理想|夢を具体的な手順に落とす|現実の制約に理想を諦めそうになる
土星 冥王星|規律と変革|難しい状況でも基盤を立て直す|責任や管理を手放しにくくなる
天王星 海王星|革新と想像力|新しい価値観をイメージする|変化の理想と実際の方法が離れる
天王星 冥王星|革新と変革|根本的な仕組みの変更を考える|急な変化と強いこだわりが衝突する
海王星 冥王星|理想と深層|目に見えないテーマを深く探る|理想や思い込みを手放しにくくなる'''
V2_PAIRS = {}
for line in V2_PAIRS_RAW.splitlines():
    pair,topic,good,bad = line.split('|')
    V2_PAIRS[frozenset(pair.split())] = (topic,good,bad)
assert len(V2_PAIRS)==45
V2_WEIGHTS = [dict(zip(V2_PLANETS,[5,5,2,2,2,1,2,2,1,1])),dict(zip(V2_PLANETS,[1,4,1,5,4,1,2,2,3,2])),dict(zip(V2_PLANETS,[3,1,5,1,5,3,4,2,1,1])),dict(zip(V2_PLANETS,[1,4,5,4,1,1,2,2,1,1])),dict(zip(V2_PLANETS,[4,2,4,2,4,3,3,2,2,2])),dict(zip(V2_PLANETS,[2,4,2,2,3,1,5,2,2,2])),dict(zip(V2_PLANETS,[2,1,4,2,2,5,2,4,4,2]))]
V2_CONTEXT = ['普段の選択では','親しい相手との関係では','仕事を進める際には','人と関わる場面では','持ち味としては','余裕がないときには','新しいことに取り組む際には']
V2_ANGLE = {0:'融合',60:'機会',90:'摩擦',120:'調和',180:'対立'}
# 天文学的に成立しない角度（既存オーブを含む最大離角から判定）
V2_ASPECT_DICTIONARY = {}
for pair,(topic,good,bad) in V2_PAIRS.items():
    for angle in V2_ANGLE:
        limit = 29 if pair==frozenset(('太陽','水星')) else 48 if pair==frozenset(('太陽','金星')) else 77 if pair==frozenset(('水星','金星')) else 180
        V2_ASPECT_DICTIONARY[pair,angle] = dict(applicable=angle-{0:8,60:5,90:6,120:6,180:8}[angle]<=limit,topic=topic,positive=good,challenge=bad,relation=V2_ANGLE[angle])

# 角度に応じた別の文章構成。ハード角を調和として扱わない。
def v2_aspect_text(pair,angle,mode,cat):
    topic,g,b=V2_PAIRS[pair]
    if angle==0:
        title=f'{topic}が一体になる' ; body=f'{g}傾向があります。二つの性質が同時に強まり、{b}ことも。'
    elif angle==60:
        title=f'{topic}を活かすきっかけ' ; body=f'機会を意識して選ぶことで、{g}力を伸ばせます。'
    elif angle==90:
        title=b+'ことも' ; body=f'{topic}の間で摩擦が生じやすく、{b}傾向。うまく調整できれば、{g}力につながります。'
    elif angle==120:
        title=g+'のが得意' ; body=f'{g}ことが自然にできるタイプ。意識せずに発揮している持ち味です。'
    else:
        title=f'{topic}の間で揺れる' ; body=f'{topic}の両方を求めるため、{b}ことも。どちらか一方に偏らないことが大切です。'
    if mode=='甘口':
        title=g+'力' if angle in (0,60,120) else topic+'を調整する力'
        body += ' 自分に合った使い方を見つけることが持ち味につながります。'
    elif mode=='辛口':
        title=b+'傾向' if angle in (0,90,180) else g+'力に頼りすぎない'
        if angle in (60,120): body += ' 得意なことだけに頼らず、必要に応じて別の方法も試したいところ。'
    return title,body

# 既存計算の返却値を拡張するだけで、描画・計算式は変更しない。
if '_v2_original_chart_data' not in globals():
    _v2_original_chart_data=natal_chart_data

def natal_chart_data(y,m,d,h,mi,unknown,place):
    data=_v2_original_chart_data(y,m,d,h,mi,unknown,place)
    if unknown:
        # 安全側：既存の確定星座以外は文章に使用しない。
        return data
    t=datetime(int(y),int(m),int(d),int(h),int(mi))-timedelta(hours=9)
    jd=swe.julday(t.year,t.month,t.day,t.hour+t.minute/60)
    raw={p:swe.calc_ut(jd,pid,swe.FLG_MOSEPH|swe.FLG_SPEED)[0] for p,pid in planets.items()}
    data['v2_degrees']={p:float(x[0]%360) for p,x in raw.items()}
    data['v2_speed']={p:float(x[3]) for p,x in raw.items()}
    _,a=swe.houses(jd,*prefecture_data[place],b'P')
    data['v2_angles']={'ASC':a[0]%360,'MC':a[1]%360,'DSC':(a[0]+180)%360,'IC':(a[1]+180)%360}
    return data

def v2_dist(a,b): return abs((a-b+180)%360-180)
def v2_patterns(data):
    if data['unknown']: return []
    edges={frozenset((a,b)):ang for a,b,ang,d in data['aspects']}
    found=[]
    for ps in combinations(V2_PLANETS,3):
        angles=sorted(edges.get(frozenset(x),-1) for x in combinations(ps,2))
        if angles==[120,120,120]: found.append(('グランドトライン',ps))
        if angles==[90,90,180]: found.append(('Tスクエア',ps))
        if angles==[60,60,120]: found.append(('小三角',ps))
    for ps in combinations(V2_PLANETS,4):
        if sorted(edges.get(frozenset(x),-1) for x in combinations(ps,2))==[90,90,90,90,180,180]: found.append(('グランドクロス',ps))
    return found

def v2_features(data):
    rows=[]; s=data['signs']
    def add(id,kind,ps,score,source,value):
        rows.append(dict(id=id,kind=kind,ps=tuple(ps),score=score,source=source,value=value))
    if not data['unknown']:
        for a,b,ang,d in data['aspects']:
            pair=frozenset((a,b))
            if V2_ASPECT_DICTIONARY[pair,ang]['applicable'] and not pair.issubset(set(V2_PLANETS[7:])):
                add(f'A:{a}:{b}:{ang}','aspect',(a,b),75+15*(1-d/orb[ang]),f'{a}×{b} {ang}° オーブ{d:.2f}°',(pair,ang))
        for side,n in data['counts'].items():
            if n>=7: add('D:'+side,'distribution',(),65+15*(n-7),f'{side}半分 {n}/10天体',side)
        for name,ps in v2_patterns(data):
            if set(ps)&set(V2_PLANETS[:5]): add('P:'+name+':'+','.join(ps),'pattern',ps,101,name+'：'+'・'.join(ps),name)
        for h,n in Counter(data['houses'].values()).items():
            ps=tuple(p for p in V2_PLANETS if data['houses'].get(p)==h)
            if n>=3 and set(ps)&set(V2_PLANETS[:5]): add('H:'+str(h),'house',ps,75+n*3,f'第{h}ハウス {n}天体：'+'・'.join(ps),h)
        deg=data.get('v2_degrees',{})
        if len(deg)==10:
            xs=sorted(deg.values()); gaps=[(xs[(i+1)%10]-x)%360 for i,x in enumerate(xs)]; span=360-max(gaps)
            if span<=120: add('S:bundle','shape',(),95,f'全天体の最小包含弧 {span:.1f}°','バンドル型')
            elif span<=180: add('S:bowl','shape',(),88,f'全天体の最小包含弧 {span:.1f}°','ボウル型')
        for p,x in deg.items():
            for a,z in data.get('v2_angles',{}).items():
                d=v2_dist(x,z)
                if d<=5: add('G:'+a+':'+p,'angle',(p,),85+5-d,f'{p} {a}から{d:.2f}°',(a,p))
    for sign,n in Counter(s.values()).items():
        ps=tuple(p for p in V2_PLANETS if s.get(p)==sign)
        if n>=3 and len(set(ps)&set(V2_PLANETS[:5]))>=2: add('C:'+sign,'cluster',ps,78+n*3,f'{sign} {n}天体：'+'・'.join(ps),sign)
    for i,p in enumerate(V2_PLANETS[:7]):
        if s.get(p) in NATAL_DAILY: add('N:'+p,'planet',(p,),58,f'{p}・{s[p]}',(p,s[p],i))
    return rows

V2_PATTERN_BODY={'グランドトライン':('自然に力がつながる','得意なことを意識せず繰り返せる一方、慣れたやり方に留まることも。'),'Tスクエア':('葛藤を原動力にする','相反する要求が重なりやすく、納得できる落としどころを探して動く傾向。'),'グランドクロス':('複数の要求を背負いやすい','違う方向の要求を同時に意識し、どれも放っておけなくなることも。'),'小三角':('持ち味を組み合わせて伸ばす','異なる能力をつなげて、具体的な機会に活かすことがテーマ。')}
V2_HOUSE_CATS={1:{0,4},2:{2,4},3:{2,3,6},4:{0,5},5:{1,6},6:{2,5},7:{1,3},8:{1,5},9:{6},10:{2,6},11:{3,6},12:{0,5}}
V2_ANGLE_CATS={'ASC':{0,3},'MC':{2,6},'DSC':{1,3},'IC':{0,5}}
V2_ANGLE_BODY={'太陽':'自分の意志や存在感','月':'親しみや感情の表現','水星':'言葉や情報への関心','金星':'美意識や人への好意','火星':'行動力や率直さ','木星':'寛容さや成長意欲','土星':'慎重さや責任感','天王星':'独自性や自由への関心','海王星':'想像力や繊細さ','冥王星':'集中力や強い存在感'}
def v2_score(f,c):
    kind=f['kind']; ps=f['ps']; val=f['value']; weights=V2_WEIGHTS[c]
    if kind in ('distribution','shape'): return f['score']+20 if c==0 else -1000
    if kind=='house' and c not in V2_HOUSE_CATS[val]: return -1000
    if kind=='angle' and c not in V2_ANGLE_CATS[val[0]]: return -1000
    if kind=='aspect':
        if c==4 and val[1] not in (0,60,120): return -1000
        if c==5 and val[1] not in (0,90,180): return -1000
    if kind=='planet' and weights[ps[0]]<3: return -1000
    relevance=max((weights[p] for p in ps),default=0)
    if relevance<3: return -1000
    return f['score']+relevance*6+sum(weights[p]>=3 for p in ps)*2

def v2_text(f,c,mode):
    k=f['kind']; v=f['value']; i=V2_MODES.index(mode)
    if k=='aspect': return v2_aspect_text(*v,mode,c)
    if k=='distribution':
        return NATAL_HEMISPHERE_TEXT[v]['titles'][i],NATAL_HEMISPHERE_TEXT[v][mode]
    if k=='planet':
        p,s,j=v; good,bad=NATAL_DAILY[s][j]
        # タイトルは当該天体の行動文から抽出し、固定カテゴリ名を使わない。
        title=(bad if mode=='辛口' or c==5 else good).split('。')[0].rstrip('。')
        body=bad if c==5 or mode=='辛口' else good if mode=='甘口' else good+bad
        return title,body
    if k=='pattern':
        title,body=V2_PATTERN_BODY[v]
        # 含まれる天体を具体的に明示して汎用パターンだけで完結させない。
        themes='・'.join(V2_ANGLE_BODY[p] for p in f['ps'])
        return title,body+f' 特に{themes}が関係する場面に表れやすいと読みます。'
    if k=='shape':
        return ('関心のある世界を深く掘る','関心がある分野に意識を集中しやすいタイプ。広く手を伸ばすより、選んだテーマを深めることに向きやすい傾向です。')
    if k=='angle':
        a,p=v; topic=V2_ANGLE_BODY[p]; scene={'ASC':'第一印象','MC':'社会での役割','DSC':'親しい相手との関係','IC':'安心できる居場所'}[a]
        return f'{scene}に表れる{topic}',f'{scene}を考える際、{topic}が目立つテーマになります。'
    if k=='house':
        area=NATAL_HOUSE_AREAS[v]; return f'{area}に意識が向きやすい',f'{area}に関わる場面が重要なテーマ。'+ '・'.join(V2_ANGLE_BODY[p] for p in f['ps'])+'がそこで結びつきやすいと読みます。'
    if k=='cluster':
        # 個人天体のうち項目との関連が最も強い天体を代表にする。
        p=max((p for p in f['ps'] if p in V2_PLANETS[:7]),key=lambda p:V2_WEIGHTS[c][p]); j=V2_PLANETS.index(p)
        good,bad=NATAL_DAILY[v][j]; return (bad if mode=='辛口' else good).split('。')[0],good+bad if mode=='普通' else good if mode=='甘口' else bad
    raise ValueError(k)

# 根拠を使い回さず、項目ごとの最適候補を選ぶ。同じ候補を三モード共通で使用。
def natal_v2_readings(data):
    rows=v2_features(data); used=set(); selections={}; readings={}; trace={}
    for c,cat in enumerate(V2_CATS):
        ranked=sorted((f for f in rows if v2_score(f,c)>0),key=lambda f:(-v2_score(f,c),f['id']))
        fresh=[f for f in ranked if f['id'] not in used]
        pick=fresh[:1]
        if pick:
            main=pick[0]
            # 関連天体を共有する独立した根拠を補足する。単独の一般文を重ねない。
            related=[f for f in fresh[1:] if f['kind']=='planet' and (set(f['ps'])&set(main['ps']) or main['kind'] in ('distribution','shape'))]
            if related: pick.append(related[0])
        for f in pick: used.add(f['id'])
        selections[cat]=pick
        readings[cat]={}; trace[cat]=[f['source'] for f in pick]
        for mode in V2_MODES:
            if not pick:
                title=f'{cat}：解釈材料が不足'; body='他の項目と重複しない確定した解釈材料が少ないため、詳しい記述を控えます。'
            else:
                title,body=v2_text(pick[0],c,mode)
                if len(pick)>1:
                    _,extra=v2_text(pick[1],c,mode)
                    if extra not in body: body+='\n\n'+extra
            # 同じタイトルを別項目で表示しない。
            if any(readings[k].get(mode,{}).get('title')==title for k in readings if k!=cat): title=cat+'：'+title
            readings[cat][mode]={'title':title,'body':body}
    return readings,trace

# 旧関数と同じインターフェース。下記関数の差し替えのみで画面に接続できる。
def natal_all_readings(data):
    return natal_v2_readings(data)

# v3: supplemental symbolic rules; conservative operational thresholds, not universal standards.
V3_SIGNS='牡羊座 牡牛座 双子座 蟹座 獅子座 乙女座 天秤座 蠍座 射手座 山羊座 水瓶座 魚座'.split()
V3_RULERS=dict(zip(V3_SIGNS,'火星 金星 水星 月 太陽 水星 金星 冥王星 木星 土星 天王星 海王星'.split()))
V3_TRAD=dict(zip(V3_SIGNS,'火星 金星 水星 月 太陽 水星 金星 火星 木星 土星 土星 木星'.split()))
V3_EXALT=dict(zip('太陽 月 水星 金星 火星 木星 土星'.split(),'牡羊座 牡牛座 乙女座 魚座 山羊座 蟹座 天秤座'.split()))
V3_SHAPE={
 'バンドル型':('狭く深く、好きなことには一直線','関心を絞ると集中しやすく、興味の薄い分野まで広げる必要性を感じにくい。'),
 'ボウル型':('自分の世界を持つ人','関心が一定の方向にまとまりやすく、自分の経験や価値観を軸に物事を捉える傾向。'),
 'バケット型':('一つの関心が全体を動かす','まとまった関心とは別に、離れた天体が示すテーマが行動のきっかけになりやすい。'),
 'シーソー型':('二つの世界を行き来する','異なる立場や関心を意識しやすく、片方だけでは納得できないことも。'),
 'ロコモーティブ型':('関心をつなげながら進む','一つの経験を次の活動につなげやすく、途中で止まるより進みながら考える傾向。'),
 'スプラッシュ型':('興味の入口がたくさんある','幅広い分野に目が向きやすく、一つに絞るより複数の関心を持つことも。'),
 'スプレー型':('関心がいくつかの分野にまとまる','いくつかの得意分野を行き来し、別々の経験を組み合わせる余地がある。')}

def v3_arc(xs):
    xs=sorted(xs); return 360-max((xs[(i+1)%len(xs)]-x)%360 for i,x in enumerate(xs))

def v3_shape(deg):
    if len(deg)!=10: return None,()
    ordered=sorted(deg,key=deg.get); xs=[deg[p] for p in ordered]
    gaps=[(xs[(i+1)%10]-x)%360 for i,x in enumerate(xs)]
    span=360-max(gaps)
    if span<=120: return 'バンドル型',()
    for p in ordered:
        others=[deg[q] for q in ordered if q!=p]
        if v3_arc(others)<=180 and min(v2_dist(deg[p],x) for x in others)>=60 and span>180:
            return 'バケット型',(p,)
    if span<=180: return 'ボウル型',()
    cuts=[i for i,g in enumerate(gaps) if g>=60]
    if len(cuts)==2:
        groups=[(cuts[1]-cuts[0])%10,(cuts[0]-cuts[1])%10]
        if min(groups)>=3 and all(sum(gaps[(a+j)%10] for j in range(1,n))<=120 for a,n in zip(cuts,groups)):
            return 'シーソー型',()
    if 100<=max(gaps)<=140 and sorted(gaps)[-2]<=60: return 'ロコモーティブ型',()
    if max(gaps)<=60 and len({int(x//30) for x in xs})>=7: return 'スプラッシュ型',()
    if len(cuts)>=3 and min((cuts[(i+1)%len(cuts)]-a)%10 for i,a in enumerate(cuts))>=2: return 'スプレー型',()
    return None,()

# Additional features are kept separate from the previous calculations.
_v3_base_features=v2_features
_v3_base_score=v2_score
_v3_base_text=v2_text
V3_RETRO={'水星':('考えを何度も練り直す','すぐに答えを出すより、自分の中で考えを整理する時間を大切にする傾向。'), '金星':('好みは自分で決める','一般的な人気より自分が納得する魅力を重視する傾向。'), '火星':('動き出す前に力をためる','行動に移す前に自分の意欲や方向を確かめる傾向。'), '木星':('自分なりの納得を求める','外から与えられた価値観をそのまま受け入れるより、自分で意味を考える傾向。'), '土星':('自分の中の基準を意識する','他人の評価だけでなく、自分が納得できる責任の果たし方を考える傾向。')}

def v2_features(data):
    rows=[f for f in _v3_base_features(data) if f['kind']!='shape']; s=data['signs']; deg=data.get('v2_degrees',{})
    def add(id,k,ps,score,source,value): rows.append(dict(id=id,kind=k,ps=tuple(ps),score=score,source=source,value=value))
    if not data['unknown']:
        shape,ps=v3_shape(deg)
        if shape: add('shape:'+shape,'shape',ps,94,shape+('：'+ps[0] if ps else '')+'（度数によるnatal独自判定）',shape)
        for p,speed in data.get('v2_speed',{}).items():
            if p in V3_RETRO and speed<0: add('R:'+p,'retro',(p,),48,f'{p}逆行（速度 {speed:.4f}°/日）',p)
        for p in V2_PLANETS[:5]:
            if p in deg and p in s:
                index=V3_SIGNS.index(s[p]); dec=min(2,int((deg[p]%30)//10)); sub=V3_SIGNS[(index+4*dec)%12]
                if dec: add('DEC:'+p,'decan',(p,),36,f'{p} {s[p]}第{dec+1}デーク（同元素方式）',(p,sub))
    for p,sign in s.items():
        if sign not in V3_SIGNS: continue
        if p in V3_EXALT:
            opposite=V3_SIGNS[(V3_SIGNS.index(sign)+6)%12]
            strength='支配' if V3_TRAD[sign]==p else '高揚' if V3_EXALT[p]==sign else '障害' if V3_TRAD[opposite]==p else '下降' if V3_EXALT[p]==opposite else None
            if strength: add('DIG:'+p,'dignity',(p,),40,f'{p}・{sign}：{strength}（伝統方式）',(p,strength))
        if p not in V2_PLANETS[:5]: continue
        chain=[p]; q=p
        while q in s and s[q] in V3_RULERS:
            q=V3_RULERS[s[q]]; chain.append(q)
            if q in chain[:-1]: break
        if len(chain)>=3 and chain[-1] in chain[:-1]:
            add('DIS:'+p,'dispositor',tuple(dict.fromkeys(chain)),55,'支配星連鎖：'+'→'.join(chain),tuple(chain))
    return rows

def v2_score(f,c):
    if f['kind'] in ('retro','decan','dignity','dispositor'):
        w=V2_WEIGHTS[c][f['ps'][0]]
        return f['score']+w*5 if w>=3 else -1000
    return _v3_base_score(f,c)

def v2_text(f,c,mode):
    k=f['kind']; v=f['value']
    if k=='shape':
        t,b=V3_SHAPE[v]
        if f['ps']: b+=' 特に'+V2_ANGLE_BODY[f['ps'][0]]+'が関心の出口になりやすいと読みます。'
        return t,b
    if k=='retro': return V3_RETRO[v]
    if k=='decan':
        p,sub=v; j=V2_PLANETS.index(p); g,b=NATAL_DAILY[sub][j]; return g.split('。')[0], '補足的には、'+(b if mode=='辛口' else g)
    if k=='dignity':
        p,strength=v; topic=V2_ANGLE_BODY[p]
        return topic+'の表れ方',topic+'について、'+('自然な形で表しやすい傾向。' if strength in ('支配','高揚') else '自分に合う表し方を模索する傾向。')
    if k=='dispositor':
        themes='と'.join(V2_ANGLE_BODY[p] for p in dict.fromkeys((v[0],v[-1])))
        return themes+'のつながり',themes+'が結びつくことが、選択の背景にあるテーマと読みます。'
    return _v3_base_text(f,c,mode)

# Explicit compound rules: require both supporting features. Avoid treating inferred actions as facts.
V3_COMPOUND=[
 (1,('金星','海王星',90),('月','木星',120),'恋は盲目タイプ','好きな相手の可能性を高く買いやすい。寛容さも重なると、相手が自分で解決すべきことまで引き受けることも。','相手の魅力を見つけ、失敗にも寛容になれるタイプ。','期待と世話焼きが重なると、相手を甘やかしすぎかねない。'),
 (2,('水星','土星',120),('火星','冥王星',90),'仕上げに時間をかけすぎる人','細部を確かめる力と、途中で手を止めにくい傾向が重なる。改善を続けた結果、当初の予定より時間を使うことも。','確認力と粘り強さが持ち味。難しい仕事にも腰を据えて取り組める。','確認と修正を続けるうちに、終わらせること自体が難しくなることも。'),
 (0,('太陽','土星',0),('月','火星',90),'我慢強いのに、感情は突然表に出る','責任を優先しやすい一方、気持ちが高ぶると反応が先に出ることも。普段の落ち着きと余裕がないときの態度に差が出やすい。','責任感と行動力を持ち、必要な場面では感情を力に変えられる。','我慢を続けた後で、感情が一気に態度に出ることも。')]
_v3_features_with_extra=v2_features

def v2_features(data):
    rows=_v3_features_with_extra(data)
    edges={(frozenset((a,b)),ang):f for f in rows if f['kind']=='aspect' for a,b in [f['ps']] for ang in [f['value'][1]]}
    for i,(c,a,b,*texts) in enumerate(V3_COMPOUND):
        x=edges.get((frozenset(a[:2]),a[2])); y=edges.get((frozenset(b[:2]),b[2]))
        if x and y:
            rows.append(dict(id='COM:'+str(i),kind='compound',ps=tuple(dict.fromkeys(x['ps']+y['ps'])),score=160,source=x['source']+' ＋ '+y['source'],value=(c,texts)))
    return rows
_v3_score_extra=v2_score
_v3_text_extra=v2_text

def v2_score(f,c):
    return (160 if f['value'][0]==c else -1000) if f['kind']=='compound' else _v3_score_extra(f,c)

def v2_text(f,c,mode):
    if f['kind']=='compound':
        _,(title,normal,sweet,sharp)=f['value']; return title,{'普通':normal,'甘口':sweet,'辛口':sharp}[mode]
    return _v3_text_extra(f,c,mode)

# ============================================================
# v4: 日常行動への翻訳・項目間の重複抑制
# 文章は natal 独自の象徴的解釈案。科学的な性格推定ではない。
# v3の計算・配置検出を維持し、文章生成のみ刷新する。
# ============================================================
# 各行: 天体組 | 調和時の見出し | 緊張時の見出し | 日常の持ち味 | 行き過ぎ・摩擦
V4_RAW = '''太陽 月|気持ちに嘘をつかない|やりたいことと落ち着く場所が違う|自分の気持ちを確かめてから進む方向を選べる。|意欲はあるのに気持ちがついてこず、決めたことを見直す場面も。
太陽 水星|考えを自分の言葉にできる|意見と自分自身が一体化しがち|考えをまとめて人に伝えることで、自分の立場もはっきりする。|自分の意見への反論を、自分自身への否定のように感じることも。
太陽 金星|好きなものに自分らしさが出る|好みと評価を切り離しにくい|服装や持ち物、身の回りの雰囲気にも自分の好みを反映しやすい。|人からどう見られるかが気になり、本当の好みより評判を優先することも。
太陽 火星|決めたら動き出せる|勝たなくてもいい場面で張り合う|目標を決めると、人に促されなくても一歩目を踏み出せる。|負けたくない気持ちが先に立ち、必要のない競争にまで力を使うことも。
太陽 木星|経験を次の挑戦に変える|予定はいつの間にか大きくなる|初めての経験にも意味を見つけ、学んだことを次の挑戦に活かせる。|先の見通しを明るく考えすぎて、使える時間以上に予定を入れることも。
太陽 土星|積み重ねで自信をつける|自分にだけ合格点が厳しい|派手な成果より、約束を守って少しずつ実績を積むことに安心感がある。|十分できていても改善点ばかりが目に入り、自分を評価するのが遅れがち。
太陽 天王星|自分で選んだ道が好き|決められた途端にやる気が落ちる|昔からの方法にも疑問を持ち、自分が納得するやり方を探せる。|理由の分からない指示には抵抗を覚え、内容より自由を奪われたことが気になる場合も。
太陽 海王星|想像の世界を形にする|理想が先に走りがち|目に見えるものだけでなく、雰囲気や物語から自分の方向性を考える。|思い描いた姿に気を取られ、実現するための条件を後回しにしがち。
太陽 冥王星|納得するまで掘り下げる|一度決めると引き返しにくい|難しいテーマでも表面で終わらせず、背景まで理解しようとする。|こだわるほど途中で手放すことが難しくなり、気づけば時間を使いすぎることも。
月 水星|気持ちを言葉で整理する|考えすぎて本音が迷子になる|話したり書いたりするうちに、自分が何を感じていたか見えてくる。|理由を考え続けるあまり、素直な感情を見失う場面も。
月 金星|居心地のよさを作る|好かれることを優先しすぎる|一緒にいる人が安心できる雰囲気を作り、気遣いを自然に形にする。|相手に合わせているうちに、自分が何を望んでいたか後回しになることも。
月 火星|気持ちが行動力になる|気持ちが態度に出るのが早い|気分が動いたときに、必要な行動へ切り替える力がある。|感情が高ぶると考える前に反応し、落ち着いてから言い方を振り返ることも。
月 木星|人の失敗にも寛容|つい甘やかしてしまう|身近な人の失敗に余裕を持って接し、次の機会を作ろうとする。|好意や気分の良さから、必要以上に許したり引き受けたりすることも。
月 土星|落ち着きを取り戻せる|弱音を吐くのが後回し|気持ちが乱れた場面でも、日課や現実的な手順を頼りに立て直せる。|困っていても自分で何とかしようとし、助けが必要なことを伝えるのが遅れがち。
月 天王星|一人の時間も大切にできる|近づきたいのに離れたくなる|人との親しさを大切にしながら、自分だけの時間も確保できる。|親密さを求めていたはずなのに、距離が縮まると窮屈に感じる場合も。
月 海王星|言葉にならない気持ちに気づく|人の気分まで背負いやすい|相手が口にしない雰囲気の変化にも意識が向きやすい。|周囲の気分に影響されて、自分がなぜ疲れているのか分からなくなることも。
月 冥王星|人の本音を深く考える|心に引っかかると長引く|表面的な反応だけで判断せず、相手の気持ちの背景を考えようとする。|気になった出来事を何度も思い返し、気持ちを切り替えるまで時間がかかることも。
水星 金星|伝え方にもセンスがある|波風を避けて本題が遠のく|同じ内容でも、相手が受け取りやすい言葉や見せ方を選べる。|言いにくい話ほど表現に気を使い、肝心な結論を後回しにすることも。
水星 火星|考えたことをすぐ試せる|説明の途中で答えが出てしまう|思いついた方法を試し、結果を見ながら次の判断に進める。|結論を急ぐあまり、相手がまだ説明している段階で話を進めることも。
水星 木星|話を広げるのが得意|話が広がって細部が抜ける|少ない情報から関連するテーマを見つけ、新しい知識につなげられる。|全体像が見えると安心し、細かな条件を確認する前に次の話題へ進みがち。
水星 土星|確認力がものをいう|確認しても確認したくなる|情報を順序立て、曖昧な点を確かめてから結論を出せる。|間違いを避けようと何度も見直し、判断を終えるまで時間がかかることも。
水星 天王星|発想が一段飛ばし|説明より先に答えが出る|他の人が同じ方法を試しているとき、別の切り口を思いつきやすい。|自分の中では話がつながっていても、説明を飛ばすと周囲が戸惑うことも。
水星 海王星|イメージを言葉にできる|想像と事実が近づきすぎる|比喩やイメージを使って、言葉にしにくい内容を伝えることが得意。|想像が広がるほど、確認した情報と推測した内容の区別が曖昧になることも。
水星 冥王星|調べ始めたら深い|気になることが頭から離れない|気になる情報の背景まで調べ、表面的な説明では見えない点に気づける。|一つの疑問に集中しすぎて、必要な答えが出た後も調べ続けることも。
金星 火星|好意を行動に移せる|惹かれる勢いと関係のペースが違う|魅力を感じた相手には、言葉や態度で好意を伝えることが自然にできる。|恋の高揚感と、実際に関係を育てる心地よいペースが食い違うことも。
金星 木星|喜びを分けるのが好き|好きなものには財布も時間も緩む|好きな相手に楽しい経験を分け、好意を惜しまず表現しやすい。|喜んでもらいたくて、予算や予定を超えてサービスしすぎることも。
金星 土星|信頼は時間をかけて育てる|好きなのに慎重になりすぎる|勢いだけで決めず、約束を守る姿勢や積み重ねを大切にする。|傷つくことを警戒し、好意があっても距離を縮める機会を逃すことも。
金星 天王星|恋人にも個性と自由を求める|恋愛に刺激がなくなると物足りない|お互いの趣味や自由な時間を認め合える関係に魅力を感じやすい。|関係が決まりきったものになると、新鮮さを求めて距離を変えたくなることも。
金星 海王星|相手の魅力を見つけるのが得意|恋をすると評価が甘くなる|好きな相手の良さや、まだ表に出ていない可能性に気づきやすい。|理想の相手像が先に立ち、実際には確かめられていない魅力まで期待することも。
金星 冥王星|浅い関係では物足りない|好きな相手ほど気持ちを確かめたくなる|大切な相手とは表面的な付き合いより、深い信頼を築こうとする。|気持ちが強いほど、相手の小さな反応まで意味を探してしまうことも。
火星 木星|挑戦を楽しめる|勢いで予定を詰め込みすぎる|新しい課題にも前向きに取り組み、動きながら経験を増やせる。|できそうだと感じると、必要な時間を見積もる前に引き受けてしまうことも。
火星 土星|勢いを継続力に変える|アクセルとブレーキが同時にかかる|思いついたことを計画に落とし、途中で投げ出さず進められる。|早く進めたい気持ちと失敗を避けたい気持ちがぶつかり、着手が遅れることも。
火星 天王星|行き詰まりを突破できる|我慢した後の方向転換が急|従来の手順がうまくいかなければ、違う方法を試すことに抵抗が少ない。|自由に動けない状況が続くと、準備が整う前に方向を変える場合も。
火星 海王星|理想を活動に変える|頑張る方向がぼやけがち|具体的な利益だけでなく、想像や理想に意味を感じる活動にも力を使える。|目的をはっきりさせないまま動き続け、何に時間を使ったのか分かりにくくなることも。
火星 冥王星|難しい局面で粘れる|途中でやめる判断が苦手|手強い問題ほど集中力を発揮し、解決するまで粘り強く取り組める。|力を注いだ分だけ引き返しにくくなり、費用や時間が見合わなくても続けることも。
木星 土星|大きな計画を現実に落とせる|広げたいのに慎重になりすぎる|可能性を考えるだけでなく、必要な条件や手順まで整理できる。|期待と心配を行き来し、次の一歩を決めるまで時間がかかることも。
木星 天王星|新しい仕組みを試せる|新しさに気を取られて準備不足|新しい方法を取り入れることで、経験の幅を広げられる。|新しい可能性が見えると、土台を整える前に次の方法へ移りたくなることも。
木星 海王星|大きなイメージを持てる|夢がふくらんで条件が抜ける|目先の条件だけでなく、将来の構想や創作の可能性を考えられる。|理想が大きくなるほど、必要な費用や時間など現実の条件が抜けやすい。
木星 冥王星|長い目で変化を起こす|目標が大きくなりすぎる|一時的な成果より、長い時間をかけて物事を変える可能性に目が向く。|達成する意味が大きいほど、日々の余裕まで削って取り組むことも。
土星 天王星|守りながら改善する|変えたいのに手放せない|既存の仕組みの良さを残しながら、不便な部分を変える方法を考えられる。|改善したい気持ちと慣れた仕組みを守りたい気持ちがぶつかることも。
土星 海王星|夢に手順を与えられる|現実を見て理想がしぼむ|漠然とした構想を具体的な作業や計画に落とし込める。|条件を厳しく考えすぎて、まだ試していない可能性まで諦めることも。
土星 冥王星|難しい状況で基盤を立て直す|責任を手放すのが難しい|負担の大きい課題でも、必要な仕組みを整えて持続できる形を考える。|管理する意識が強くなり、任せてもよい部分まで抱え込むことも。
天王星 海王星|新しい価値観を想像する|変化の理想と手段が離れる|新しい価値観や社会のあり方に関心を向けやすい。|理想の変化を思い描く一方、実際の方法がまだ具体的でない場合も。
天王星 冥王星|根本から見直す視点|変化とこだわりがぶつかる|部分的な調整だけでなく、仕組みそのものの見直しに関心が向く。|急な変化を求める気持ちと、譲れないこだわりが衝突することも。
海王星 冥王星|目に見えないテーマを探る|思い描いた意味を手放しにくい|表面には出ない価値観や想像の世界を深く考えるテーマ。|一つの理想や意味づけに集中して、別の見方を考えにくくなる場合も。'''
V4_PAIRS={}
for line in V4_RAW.splitlines():
    pair,plus,minus,good,bad=line.split('|')
    V4_PAIRS[frozenset(pair.split())]=(plus,minus,good,bad)
assert set(V4_PAIRS)==set(V2_PAIRS)

# 項目に直接関係する天体が含まれることを確認する。
V4_CORE=[{'太陽','月'},{'金星','火星','月'},{'水星','火星','土星','太陽'},{'水星','月','金星'},{'太陽','水星','火星','木星'},{'土星','月','火星'},{'木星','天王星','海王星','水星'}]

def v4_aspect_text(f,c,mode):
    pair,ang=f['value']; plus,minus,g,b=V4_PAIRS[pair]
    if ang==0:
        # 融合: 同じ性質が強調される。無条件に調和とはしない。
        t,body=(plus,g+' '+b) if mode!='辛口' else (minus,b+' '+g)
    elif ang==60:
        t,body=plus,g+' 意識して使うほど持ち味を活かせそうです。'
        if mode=='辛口': t,body='活かしたい'+plus,g+' 機会があっても使わなければ持ち味は表れにくいもの。'
    elif ang==120:
        t,body=plus,g
        if mode=='辛口': body+=' 自然にできる分、そのやり方以外も選べることを忘れずに。'
        elif mode=='甘口': body+=' 力まずに使える持ち味になりそうです。'
    elif ang==90:
        t,body=minus,b
        if mode=='甘口': t,body=plus+'ための工夫',b+' 二つの性質の折り合いがつけば、'+V2_PAIRS[pair][1]+'力につながります。'
        elif mode=='普通': body+=' '+g
    else:
        t,body=minus,b+' 状況によって、どちらの気持ちを優先するかが変わりやすい傾向です。'
        if mode=='甘口': t,body='両方を活かす'+V2_PAIRS[pair][0],b+' '+g
    return t,body

# 性質の複合ルール。明示した条件がすべてそろった場合のみ採用。
# ユーザー提示の文例は根拠ではなく表現の方向性として扱う。
# condition: A=(天体,天体,許容アスペクト)、N=(天体,星座)、D=(方向,最低数)
V4_COMBOS=[
(0,'contrast',(('A','太陽','土星',(0,90,180)),('A','月','火星',(0,90,180))), '我慢強いのに反応は早い','責任を果たすことと気持ちを行動に移すこと、その両方に意識が向きやすい。','普段は責任を優先していても、余裕がなくなると態度に気持ちが出やすいタイプ。落ち着いてから、我慢していたことに気づく場合も。','気持ちを抑えることと、気持ちを整理することは別。限界まで我慢してから反応すると、周囲には突然に見えかねない。'),
(0,'reinforce',(('D','左',8),('A','太陽','天王星',(0,60,120))), '自分のやり方を見つける人','自分で方向を決め、既存の方法にも別の選択肢を見つけられる。','自分で考えて動くことを好み、昔からの方法にも納得できる理由を求める。自由に工夫できる場面で持ち味が出やすい。','方法を指定されると、内容よりも自分で決められないことが気になりがち。'),
(1,'reinforce',(('A','金星','海王星',(0,90,180)),('A','月','木星',(0,90,120,180))), '恋をすると採点が甘くなる','相手の魅力や可能性を見つけ、失敗にも寛容になりやすい。','好きな相手の可能性に期待し、失敗にも寛容になりがち。相手のためを思う気持ちが強いほど、本来は相手が解決することまで引き受ける場合も。','相手の将来性を買いすぎると、今の相手ではなく理想の相手と付き合っているような状態になりかねない。甘やかしすぎにも注意。'),
(1,'contrast',(('A','金星','天王星',(0,90,180)),('A','月','土星',(0,90,180))), '恋愛には自由も安心も欲しい','自分のペースを守りながら、安心できる関係を慎重に育てようとする。','自分の時間も大切なのに、関係に不安があると相手の気持ちが気になる。自由と安心の両方を求めるため、距離感が難しいことも。','自由を求める気持ちと傷つきたくない気持ちが重なると、近づきたいのに自分から距離を置く場合も。'),
(1,'contrast',(('A','金星','火星',(0,90,180)),('A','金星','土星',(90,180))), '惹かれるのは早くても慎重派','恋の高揚感を持ちながら、長く続けられる関係かも考えられる。','魅力を感じるのは早くても、実際に関係を進める段階では慎重になることも。好意と失敗を避けたい気持ちが同時に働きやすい。','気持ちだけが先に進み、態度は慎重なまま。相手に好意が伝わらず、機会を逃すことも。'),
(2,'reinforce',(('A','水星','土星',(0,60,120)),('A','火星','冥王星',(0,90,180))), '完成の基準が高くなりがち','確認力と粘り強さが重なり、難しい仕事にも時間をかけて取り組める。','細かく確認しながら進めるのが得意で、簡単には途中で手を止めない。仕上げのための作業を重ね、予定以上に時間を使うことも。','問題を見つける力と最後までやり切りたい気持ちが重なると、終わらせること自体が難しくなりがち。'),
(2,'complement',(('A','水星','天王星',(0,60,120)),('A','火星','土星',(60,120))), '思いつきを実用に変える人','別の方法を思いつくだけでなく、具体的な手順を立てて実行できる。','不便な仕組みを見ると別の方法が浮かびやすい。発想だけで終わらず、使える手順に落とし込む仕事にも向きやすい。','新しい方法を考えて実行する力がある分、必要性を確認しないまま改善を始めないようにしたいところ。'),
(3,'contrast',(('A','水星','金星',(0,60,120)),('A','月','火星',(90,180))), '言葉は柔らかいのに反応は正直','相手への伝え方を考える力と、気持ちを行動へ移す力がある。','普段は相手に合わせた言葉を選ぶのに、感情が高ぶる場面では表情や態度のほうが先に出ることも。','言葉で穏やかに済ませたつもりでも、気持ちが態度に表れてしまう場合がある。'),
(4,'complement',(('A','水星','海王星',(60,120)),('A','水星','土星',(60,120))), '感覚を説明できる人','イメージを受け取る力と、情報を整理する力を組み合わせられる。','雰囲気や感覚で捉えたことを、順序立てて伝えられるのが持ち味。抽象的な発想と具体的な説明をつなぐ役割に向きやすい。','説明力があるからこそ、想像した内容と確認した事実を分けておきたいところ。'),
(5,'reinforce',(('A','太陽','土星',(0,90,180)),('A','水星','土星',(0,90,180))), '自分の採点だけ厳しい','責任を果たす意識と、根拠を確かめる慎重さを持つ。','やるべきことを果たしても、次の改善点が気になりやすい。できた部分より不十分な点を先に数える傾向が重なる。','確認を終えても自分の中の合格点に届かず、必要以上にやり直すことも。'),
(6,'complement',(('A','木星','海王星',(0,60,120)),('A','水星','土星',(60,120))), '大きな構想を具体化できる','豊かな構想を持ちながら、情報を整理して実現の道筋を考えられる。','将来の可能性や創作のイメージを、現実的な計画へ落とすところに伸ばせる力がある。','構想が大きいほど、計画の対象を絞ることが大切。全部を同時に具体化しようとしない。'),
]

def v4_match(data,rows,condition):
    k,*v=condition
    if k=='A':
        a,b,angles=v
        found=[f for f in rows if f['kind']=='aspect' and f['value'][0]==frozenset((a,b)) and f['value'][1] in angles]
        return max(found,key=lambda f:f['score']) if found else None
    if k=='D':
        side,n=v
        return next((f for f in rows if f['id']=='D:'+side and data['counts'].get(side,0)>=n),None) if not data['unknown'] else None
    if k=='N':
        p,s=v
        return next((f for f in rows if f['id']=='N:'+p and data['signs'].get(p)==s),None)
    return None

# ASCと月の性質を比較する表裏ルール。星座名だけでなく対比が明確な組のみ。
V4_OUT_IN={('獅子座','乙女座'):('堂々として見えて、内心は細部が気になる','第一印象には自分を表現する力が出やすい一方、心の中では細かな点を見直して安心したい傾向。'),('射手座','蟹座'):('自由に見えて、安心できる居場所も必要','外からは開放的な印象でも、心の中では身近な人とのつながりや安心できる場所を大切にしやすい。'),('水瓶座','蟹座'):('さっぱり見えて、実は情が深い','独自の距離感を持つように見られやすくても、内面では親しい人との心のつながりを大切にする傾向。'),('山羊座','双子座'):('落ち着いて見えて、頭の中は忙しい','慎重な印象を持たれやすい一方、内面では新しい話題や情報に関心が移りやすい。')}

# 過去版の3個の複合ルールを置き換える。新旧の根拠重複を防ぐ。
def v4_features(data):
    rows=[dict(f) for f in v2_features(data) if f['kind']!='compound']
    for i,(c,rel,conds,title,sweet,normal,sharp) in enumerate(V4_COMBOS):
        fs=[v4_match(data,rows,x) for x in conds]
        if all(fs):
            rows.append(dict(id=f'V4:C{i}',kind='v4combo',ps=tuple(dict.fromkeys(p for f in fs for p in f['ps'])),score=155,source=' ＋ '.join(f['source'] for f in fs),value=(c,rel,title,sweet,normal,sharp),parts=tuple(f['id'] for f in fs)))
    if not data['unknown']:
        asc,moon=data.get('asc'),data['signs'].get('月')
        if (asc,moon) in V4_OUT_IN:
            t,b=V4_OUT_IN[asc,moon]
            rows.append(dict(id='V4:outerinner',kind='v4combo',ps=('月',),score=116,source=f'ASC・{asc} ＋ 月・{moon}',value=(0,'outerinner',t,b,b,b),parts=('N:月',)))
    return rows

def v4_score(f,c):
    if f['kind']=='v4combo': return f['score'] if f['value'][0]==c else -1000
    score=v2_score(f,c)
    if score<=0: return score
    if f['kind']=='aspect':
        if not set(f['ps'])&V4_CORE[c]: return -1000
        if c==1 and '金星' not in f['ps'] and not set(f['ps'])&{'月','火星'}: return -1000
        if c==1 and set(f['ps'])&{'金星'}: score+=8
    # 抽象的な補助材料は、具体的な個人天体の解釈を押しのけない。
    if f['kind'] in ('decan','dignity','dispositor','retro'): score-=18
    if f['kind']=='shape': score-=8
    if f['kind']=='distribution' and c==0: score+=8
    return score

def v4_text(f,c,mode):
    if f['kind']=='aspect': return v4_aspect_text(f,c,mode)
    if f['kind']=='v4combo':
        _,rel,title,sweet,normal,sharp=f['value']; return title,{'甘口':sweet,'普通':normal,'辛口':sharp}[mode]
    t,b=v2_text(f,c,mode)
    # 既存のセリフ風・疑問形見出しを、説明的な表現に調整。
    if f['kind']=='distribution':
        side=f['value']; titles={'左':'自分で決めて動きたい人','右':'人との関わりから道が開ける','上':'外の世界で力を試したい','下':'自分の居場所が力の源'}
        t=titles[side]
    return t,b

# 全項目の主役を決定してから補足を配分。複合ルールが使った根拠も予約する。
def v4_select(data):
    rows=v4_features(data)
    ranked={c:sorted((f for f in rows if v4_score(f,c)>0),key=lambda f:(-v4_score(f,c),f['id'])) for c in range(7)}
    used=set(); chosen={c:[] for c in range(7)}
    def ids(f): return {f['id'],*f.get('parts',())}
    # 最も固有性が高い項目を先に確保。基本性格は分布などの専用候補を持つ。
    for c in (0,1,2,3,4,5,6):
        candidates=[f for f in ranked[c] if not ids(f)&used]
        if not candidates: continue
        f=candidates[0]; chosen[c].append(f); used.update(ids(f))
    # 主役の決定後、関連する別の根拠を補う。複合ルールはそれ単体で完結。
    for c in range(7):
        if not chosen[c]: continue
        main=chosen[c][0]
        if main['kind']=='v4combo': continue
        candidates=[f for f in ranked[c] if not ids(f)&used and f['kind']=='planet' and (set(main['ps'])&set(f['ps']) or (c==0 and main['kind'] in ('shape','distribution')))]
        if candidates:
            f=candidates[0]; chosen[c].append(f); used.update(ids(f))
    return chosen


def natal_v4_readings(data):
    chosen=v4_select(data); readings={}; trace={}; seen={m:set() for m in V2_MODES}
    for c,cat in enumerate(V2_CATS):
        fs=chosen[c]; readings[cat]={}; trace[cat]=[]
        for f in fs:
            trace[cat].append({'rule':f['id'],'source':f['source'],'kind':f['kind'],'score':round(v4_score(f,c),2),'relation':f['value'][1] if f['kind']=='v4combo' else None})
        for mode in V2_MODES:
            if not fs:
                t=cat+'の解釈材料が不足'; b='確定した配置から、他の項目と異なる傾向を十分に読み取れないため、詳しい記述は控えます。'
            else:
                t,b=v4_text(fs[0],c,mode)
                if len(fs)>1:
                    _,extra=v4_text(fs[1],c,mode)
                    if extra and extra not in b: b+='\n\n'+extra
            # 同一見出しの場合のみ別の根拠に対応する補足を使う。捏造による水増しなし。
            if t in seen[mode]:
                if len(fs)>1:
                    t2,_=v4_text(fs[1],c,mode)
                    if t2 not in seen[mode]: t=t2
                if t in seen[mode]: t=cat+'：'+t
            seen[mode].add(t)
            readings[cat][mode]={'title':t,'body':b}
    return readings,trace

def natal_all_readings(data):
    return natal_v4_readings(data)

# v4.1: actual sample review -- short titles, context relevance, configuration-specific readings.
# 行順: 12星座、列順: 太陽/月/水星/金星/火星/木星/土星。
V4_SIGN_HEADS_RAW='''思い立ったらまず行動|気持ちの切り替えが早い|話は結論から|恋は駆け引きより直球|新しい挑戦に燃える|未知の世界へ踏み出す|先を急ぎすぎることも
自分のペースを大切に|慣れた居場所が落ち着く|納得するまで考える|居心地のよさが大切|始めたら粘り強い|小さな積み重ねが実になる|変化に時間がかかる
好奇心が次の扉を開く|話すと気分が変わる|情報をつなぐのが得意|会話が楽しい相手に弱い|興味のある方へ動く|知識が可能性を広げる|考えが散らばりやすい
身近な人を大切にする|安心できる場所が必要|相手の気持ちも考える|親しさと安心感が大切|守りたいものが力になる|人が育つ環境を作る|気持ちを抱え込みがち
自分らしさを表現する|認められると力が湧く|伝え方に個性が出る|特別感のある恋が好き|自分の力を試したい|表現するほど世界が広がる|評価が気になりやすい
小さな違いを見逃さない|整った状態だと安心する|具体的な点まで確認する|細やかな気遣いに惹かれる|改善点があると動き出す|役に立つ力を磨く|細部が気になりすぎる
双方が納得する形を探す|穏やかな関係が心地よい|比較して答えを見つける|対等で無理のない恋|周囲と調整しながら進む|人との協力で広がる|両方の意見が気になる
表面だけでは納得しない|簡単には心を開かない|背景まで知りたくなる|深く結びつける関係が好き|本気になると集中する|深い経験から成長する|気持ちを切り替えにくい
自由に可能性を探す|新しい経験で元気になる|全体像をつかむのが得意|一緒に楽しめる人が好き|未知の目標に向かう|経験が視野を広げる|先の可能性を追いすぎる
理想を現実にしたい|先の見通しがあると安心|実際に使えるかが重要|信頼できる相手を選ぶ|目標を決めて着実に進む|経験を実績に変える|自分への基準が高い
自分が納得する答えを探す|一人の時間も欠かせない|別の視点から考える|個性を尊重する恋|独自の方法を試したい|新しい仕組みに可能性|自分の考えにこだわる
感性が自分の世界を広げる|自分だけの心の世界がある|雰囲気やイメージで理解|心のつながりに惹かれる|共感できることに動く|感性を可能性に変える|人の気持ちを背負いやすい'''
V4_SIGN_HEADS={s:tuple(line.split('|')) for s,line in zip(V3_SIGNS,V4_SIGN_HEADS_RAW.splitlines())}
assert all(len(x)==7 for x in V4_SIGN_HEADS.values())
# 人間関係で金星を読む際は、恋愛文をそのまま持ち込まない。
V4_SOCIAL_VENUS=dict(zip(V3_SIGNS,[
('率直な人と付き合いやすい','遠回しなやりとりより、気持ちが分かりやすい関係に安心しやすい。'),
('無理なく続く付き合いが好き','一緒にいて気を使いすぎず、心地よい時間を共有できる人との付き合いを大切にする。'),
('会話が合うと距離が縮まる','共通の話題や新しい情報を楽しめる人とは自然と親しくなりやすい。'),
('身近な人への気遣いが自然','親しい人が過ごしやすいように、さりげなく世話を焼くことも。'),
('好意は分かりやすく伝えたい','親しい人の良さを言葉や態度にして伝え、楽しい時間を作ることを好む。'),
('気遣いは具体的な形で','相手が必要としていることを見つけて、実際に役立つ手助けをする傾向。'),
('対等に付き合える関係が好き','お互いの立場を尊重し、どちらかだけが無理をしない関係を好む。'),
('広さより信頼の深さ','多くの人と浅く関わるより、心を許せる相手との信頼を大切にしやすい。'),
('一緒に世界を広げたい','共通の経験や新しい場所を楽しめる人との関係に魅力を感じやすい。'),
('付き合いは信頼の積み重ね','その場の盛り上がりだけでなく、約束を守る姿勢や長く続く関係を重視する。'),
('違う個性も楽しめる','好みが違っても、お互いを変えようとせずに関われる関係を好む。'),
('気持ちが通じる関係が好き','言葉だけでなく相手の雰囲気や感情も受け取り、共感を大切にする。')]))
# アングルは具体的な表れ方として読む（星座との合成は別根拠）。
V4_ANGULAR_DAILY={
'太陽':('自分の意志を表に出す','自分が何を目指しているかを態度や選択に表しやすい。'),
'月':('感情が表情に表れやすい','安心できるかどうかが、表情や振る舞いにも表れやすい。'),
'水星':('考えを伝える力が目立つ','状況を把握して情報を伝えたり、話しながら整理したりする場面で力が出やすい。'),
'金星':('好みや気遣いが表に出る','言葉遣いや身の回りの雰囲気、相手への接し方にも好みや美意識が表れやすい。'),
'火星':('動き出しが分かりやすい','意欲や率直さが態度に表れやすく、動くべきだと感じた場面では自分から動きやすい。'),
'木星':('可能性を見つける視点','目の前の条件だけでなく、そこから何が広がるかを考えやすい。'),
'土星':('慎重さが表に出る','必要な準備や責任を考えてから動く姿勢が目立ちやすい。'),
'天王星':('独自のやり方が目立つ','慣習に合わせるより自分の方法を考える姿勢が表れやすい。'),
'海王星':('感覚的な受け取り方','目に見える事実だけでなく、雰囲気やイメージにも意識が向きやすい。'),
'冥王星':('物事に深く向き合う','関心を持った対象に表面的な理解で済ませず、深く関わろうとする傾向。')}
_v4_prev_features=v4_features
_v4_prev_score=v4_score
_v4_prev_text=v4_text

def v4_features(data):
    rows=_v4_prev_features(data)
    edges={frozenset(f['ps']):f for f in rows if f['kind']=='aspect'}
    # パターンの辺を保存し、具体的な天体の関係に結び付ける。
    for f in rows:
        if f['kind']=='pattern':
            legs=[edges.get(frozenset(pair)) for pair in combinations(f['ps'],2)]
            legs=[x for x in legs if x]
            f['legs']=tuple(legs)
            f['source']+='（'+' / '.join(x['source'] for x in legs)+'）'
            f['parts']=tuple(x['id'] for x in legs)
    # 個人天体を含む明確な偏りのみ。10天体の星座が確定した場合に限定。
    if len(data['signs'])==10:
        element=Counter(('火','土','風','水')[V3_SIGNS.index(s)%4] for s in data['signs'].values())
        modality=Counter(('活動','不動','柔軟')[V3_SIGNS.index(s)%3] for s in data['signs'].values())
        polarity=Counter(('陽','陰')[V3_SIGNS.index(s)%2] for s in data['signs'].values())
        for k,counts,n in [('element',element,5),('modality',modality,6),('polarity',polarity,8)]:
            val,num=counts.most_common(1)[0]
            if num>=n and list(counts.values()).count(num)==1:
                rows.append(dict(id='BAL:'+k,kind='v4balance',ps=(),score=60,source=f'{k}：{val} {num}/10天体',value=(k,val)))
    return rows

V4_BALANCE={
'火':('動いてから見えてくる','まず試すことに意欲が向きやすく、考えるだけで終わらせない傾向。'),
'土':('実際に使えるかが大切','理想だけでなく、手順や成果など具体的な形に意識が向きやすい。'),
'風':('考えや情報をつなぐ','新しい考え方や会話から次の可能性を見つける傾向。'),
'水':('気持ちや雰囲気を大切に','目に見える条件だけでなく、自分や周囲の感情にも意識が向きやすい。'),
'活動':('最初の一歩を作る','状況を待つより、自分から始めることに力が向きやすい。'),
'不動':('決めたことを続ける','納得した方法や価値観を維持することに力が向きやすい。'),
'柔軟':('状況に合わせて変えられる','変化に応じて方法を調整することに意識が向きやすい。'),
'陽':('外に働きかける','自分から表現したり、周囲に働きかけたりする方向に意識が向きやすい。'),
'陰':('まず自分の中で受け止める','情報や感情を内面で受け止めてから動く方向に意識が向きやすい。')}

def v4_score(f,c):
    k=f['kind']
    if k=='v4balance': return 65 if c==0 else 52 if c in (4,5) else -1000
    score=_v4_prev_score(f,c)
    if score<=0: return score
    # 仕事等では、特定の恋愛関係を前提とした記述を出さない。
    if k=='aspect' and c!=1 and '金星' in f['ps']:
        if set(f['ps'])&{'火星','木星','土星','天王星','海王星','冥王星'}: return -1000
    if k=='planet' and c!=1 and c!=3 and f['ps']==('金星',): return -1000
    if k=='pattern':
        if c not in (0,4,5,6): return -1000
        if c==4 and f['value'] not in ('小三角','グランドトライン'): return -1000
        if c==5 and f['value'] not in ('Tスクエア','グランドクロス'): return -1000
        if not f.get('legs'): return -1000
    if k in ('house','cluster','angle'):
        # 配置は残すが、具体的な行動を示す近いアスペクトを優先。
        score-=10
        if k=='angle' and f['value'][0] in ('ASC','MC'): score+=5
        if k=='house' and c==4: score-=10
    if k in ('decan','dignity','dispositor','retro'): score-=12
    if k=='aspect' and c==6 and f['value'][1] in (90,180): score-=15
    return score

def v4_text(f,c,mode):
    k=f['kind']; val=f['value']
    if k=='v4balance': return V4_BALANCE[val[1]]
    if k=='planet' or k=='cluster':
        if k=='planet': p,s,j=val
        else:
            s=val; p=max((p for p in f['ps'] if p in V2_PLANETS[:7]),key=lambda p:V2_WEIGHTS[c][p]); j=V2_PLANETS.index(p)
        if c==3 and p=='金星': return V4_SOCIAL_VENUS[s]
        t,b=_v4_prev_text(f,c,mode)
        # 元の文章を短い見出しに戻す。辛口の本文との対応を保つ。
        head=V4_SIGN_HEADS[s][j]
        if (mode=='辛口' or c==5) and k=='planet':
            # 短所文が長い場合は主節を切り出さず、そのまま残す。
            return t,b
        return head,b
    if k=='pattern':
        legs=f.get('legs',()); candidates=[x for x in legs if v4_score(x,c)>0]
        if not candidates: candidates=list(legs)
        # 同じ天体関係の重複を避け、中心天体の2つの関係を具体的に読む。
        first=max(candidates,key=lambda x:(v4_score(x,c),x['score'],x['id']))
        others=[x for x in candidates if x is not first and set(x['ps'])&set(first['ps'])]
        if not others: others=[x for x in legs if x is not first]
        t,b=v4_aspect_text(first,c,mode)
        if others:
            second=max(others,key=lambda x:(v4_score(x,c),x['score'],x['id']))
            _,extra=v4_aspect_text(second,c,mode)
            if extra not in b: b+='\n\n'+extra
        return t,b
    if k=='angle':
        a,p=val;t,b=V4_ANGULAR_DAILY[p]
        if a=='MC': b='仕事や社会的な役割では、'+b[0].lower()+b[1:]
        elif a=='ASC': b='人と初めて接する場面では、'+b
        elif a=='DSC': b='親しい関係の中で、'+b
        else: b='安心できる環境では、'+b
        return t,b
    if k=='aspect':
        t,b=_v4_prev_text(f,c,mode)
        # 調和角では弱点を断定せず、課題は性質の活用に限定。
        pair,ang=val; plus,minus,good,bad=V4_PAIRS[pair]
        if ang==60:
            t=plus if mode!='辛口' else plus+'ための機会'
            b=good if mode=='普通' else good+' 意識して機会を選ぶほど活かせる持ち味です。' if mode=='甘口' else good+' 得意なことも、実際に試す機会がなければ力になりにくいもの。'
        if ang==90 and mode=='甘口': t=plus; b=bad+' 折り合いをつけることで、'+good
        return t,b
    return _v4_prev_text(f,c,mode)

# v5: 意味タグによる重複抑制と、条件付きの行動解釈。
# すべて占星術の象徴から導いた独自の文章仮説。人物情報・乱数は使用しない。
V5_PAIR_TAGS = dict(zip(V4_PAIRS, [
 '自己一致','自己判断','美意識','競争','拡大','自己評価','独立','理想','執着',
 '感情整理','調和','感情反応','寛容','感情抑制','距離感','感受性','執着',
 '伝達','即断','拡大','確認','発想','想像','探究',
 '恋の速度','寛容','信頼','距離感','理想化','執着',
 '拡大','継続','改革','目的','集中','計画','改革','理想','拡大',
 '改革','計画','責任','理想','改革','執着'
]))
assert len(V5_PAIR_TAGS)==45
# 星座の性質は天体の役割ごとに異なる。重複検出用の狭い意味ラベル。
V5_SIGN_TAGS = dict(zip(V3_SIGNS, [
 ('即断','感情反応','即断','恋の速度','即断','拡大','即断'),
 ('継続','安心','確認','安心','継続','継続','変化抵抗'),
 ('好奇心','感情整理','伝達','会話','好奇心','好奇心','好奇心'),
 ('保護','安心','共感','保護','保護','保護','感情抑制'),
 ('自己表現','自己評価','自己表現','特別感','競争','自己表現','自己評価'),
 ('確認','安心','確認','気遣い','改善','改善','確認'),
 ('調和','調和','調和','調和','調和','調和','調和'),
 ('探究','信頼','探究','執着','集中','探究','執着'),
 ('独立','好奇心','全体像','距離感','好奇心','拡大','拡大'),
 ('計画','安心','計画','信頼','継続','計画','自己評価'),
 ('独立','距離感','発想','距離感','改革','改革','独立'),
 ('感受性','感受性','想像','共感','目的','想像','感受性')
]))
# すべての条件が存在するときだけ成立する独立した複合解釈。
# 角度の意味を混同しないよう、調和と緊張を必要に応じて限定。
V5_EXTRA_COMBOS = [
(0,'reinforce',(('D','左',8),('N','太陽','水瓶座')), '自分の納得が最優先', '周りの常識に縛られず、自分で考えて選んだ道を進める人。新しい意見も、自分なりに理解して取り入れられます。','新しい考え方には柔軟なのに、自分の判断には意外と頑固。相談することはあっても、意見を聞くというより考えを整理するためだったりします。','人の意見を聞くことと、採用することは別。自分で決めたい気持ちが強すぎると、相談相手には結論が決まっているように映ることも。'),
(0,'reinforce',(('D','左',8),('N','太陽','乙女座')), '気づいたことは自分で片づけたい', '小さな不便にも目が向き、自分から改善を始められる人。指示がなくても、必要な作業を見つけて動きやすいタイプです。','周りのやり方を見ていると、改善できそうな部分が気になりがち。任せていたはずのことまで自分で手を出し、結局作業が増えることも。','細かい違いに気づく力と、自分で進めたい気持ちが重なるタイプ。気になることを全部引き受けていては、自由に使える時間がなくなりかねません。'),
(1,'reinforce',(('A','金星','海王星',(90,180)),('N','月','蟹座')), '恋は盲目タイプ', '好きな相手のよさを見つけ、安心できる居場所を作ろうとする人。気持ちを受け止める優しさが愛情表現になりやすい。','好きになると相手の欠点にも甘く、まだ見えていない可能性に期待しがち。世話を焼くことも好きなため、相手が自分で解決することまで引き受けかねない。','相手の可能性を信じることと、相手の問題を背負うことは別。期待と世話焼きが重なると、恋人を甘やかしすぎることも。'),
(1,'reinforce',(('N','金星','天秤座'),('A','太陽','金星',(0,))), '好みには意外と厳しい', '身だしなみや振る舞いなど、相手の魅力を見つける目を持つタイプ。自分の好みを大切にした恋愛を楽しめそうです。','恋愛には見た目や雰囲気も重要。相手の振る舞いや服装などに自分なりの美意識があり、好みが合わないと気持ちが盛り上がりにくいことも。','相手の魅力を自分の美意識で判断しがち。外見や印象に気を取られ、相手の中身を知る機会を逃さないようにしたいところ。'),
(2,'reinforce',(('A','火星','冥王星',(0,)),('N','火星','蠍座')), '難題ほど燃える。引き際を見失うことも', '難しい問題に出会うほど集中力を発揮しやすいタイプ。すぐに結果が出なくても粘れるため、長期的な課題で力を活かせそうです。','簡単な仕事より、手強い問題に直面したときに本領を発揮しやすい。時間や労力が見合わなくなっても、解決すること自体が目的になりかねない一面も。','ここまでやったのだから最後まで、と続けるうちに必要以上の時間を費やしがち。粘り強さを活かすには、着手前に終わりの基準も決めておきたいところ。'),
(2,'complement',(('N','水星','乙女座'),('A','水星','火星',(60,120))), '改善案が浮かぶとすぐ試す', '細かな不備を見つける力と、考えを行動に移す力がつながりやすい。現場で試しながら仕組みを整える作業に向きそうです。','不便な部分に気づくと、頭の中で改善案が浮かび、実際に試したくなるタイプ。検討だけで終わらず、使える形まで持っていきやすい。','改善案をすぐ試せることは長所ですが、急ぎの本来業務があるときは優先順位を確認してから取りかかりたいところ。'),
(3,'complement',(('A','月','水星',(60,120)),('A','水星','金星',(60,120))), '気持ちの言語化が得意', '相手が受け取りやすい言葉で、自分や周囲の気持ちを整理できるタイプ。話し合いの場でも力を活かせそうです。','気持ちを言葉にすることと、言い方を選ぶことが得意になりやすい。話がこじれた場面でも、何が引っかかっていたのかを整理する役に回れそうです。','言葉にするのが得意でも、全員の気持ちを代わりに整理する必要はありません。自分の意見を伝える時間も大切に。'),
(4,'complement',(('A','水星','天王星',(60,120)),('A','水星','土星',(60,120))), 'ひらめきを検証できる人', '新しい切り口を見つけるだけでなく、根拠を確認しながら実用性を高めることにも向きやすい。','人と違う発想が浮かんでも、そのまま押し通すのではなく、使える方法か確かめられるのが持ち味。新しさと確実さを両立する場面で力が出そうです。','発想と検証のどちらも得意でも、検討する案を増やしすぎる必要はありません。試せる範囲を絞ると強みを使いやすい。'),
(5,'contrast',(('A','火星','土星',(90,180)),('A','火星','木星',(0,90,180))), '勢いで引き受け、着手で悩む', '挑戦したい気持ちと慎重さを併せ持つタイプ。行動する前に条件を整えられると、勢いを継続力に変えやすい。','新しい課題を引き受けるときは前向きなのに、いざ始めると失敗が気になって慎重になりがち。意欲と準備のペースに差が出ることも。','勢いで予定を入れた後、慎重になって動けなくなることも。引き受ける段階で、時間と準備の負担を見積もっておきたいところ。'),
(6,'complement',(('A','水星','海王星',(60,120)),('A','金星','海王星',(60,120))), '雰囲気を形にできる感性', '言葉やイメージを使い、魅力や雰囲気を表現する分野に可能性があります。','感覚的に捉えた魅力を、言葉や見せ方で表現することに伸ばせる力がありそうです。文章やデザインなど、感覚を伝える活動が一つの入口に。','感性を活かすには、頭の中のイメージを人に伝わる形にする機会も必要。小さな作品や表現から試していきたいところ。'),
]
V4_COMBOS.extend(V5_EXTRA_COMBOS)
V5_COMBO_TAGS = ['感情抑制','独立','理想化','距離感','恋の速度','確認','改善','感情反応','伝達','自己評価','計画','独立','改善','理想化','美意識','集中','改善','伝達','発想','計画','想像']
assert len(V5_COMBO_TAGS)==len(V4_COMBOS)

def v5_tags(f,c):
    k=f['kind']; v=f['value']
    if k=='aspect': return {V5_PAIR_TAGS[v[0]]}
    if k=='planet': return {V5_SIGN_TAGS[v[1]][v[2]]}
    if k=='cluster':
        p=max((p for p in f['ps'] if p in V2_PLANETS[:7]),key=lambda p:V2_WEIGHTS[c][p]); return {V5_SIGN_TAGS[v][V2_PLANETS.index(p)]}
    if k=='distribution': return {{'左':'独立','右':'調和','上':'自己表現','下':'安心'}[v]}
    if k=='v4combo':
        if f['id'].startswith('V4:C'): return {V5_COMBO_TAGS[int(f['id'][4:])]}
        return {'表裏'}
    if k=='pattern': return set().union(*(v5_tags(x,c) for x in f.get('legs',())))
    return set()

# 項目に合わない文を、タイトル変更だけで転用しない。
def v5_score(f,c):
    score=v4_score(f,c); k=f['kind']
    if score<=0: return score
    if k=='aspect' and c==3 and not set(f['ps'])&{'月','水星','金星'}: return -1000
    if k=='aspect' and c==3 and set(f['ps'])=={'太陽','月'}: return -1000
    if k=='angle' and c==5: return -1000 # 角度への近さだけで弱点を断定しない
    if k in ('dignity','decan','dispositor','retro'): score-=22
    if k=='planet' and c==2 and f['ps']==('土星',): score-=18
    if k=='v4combo' and c==0 and 'D:左' in f.get('parts',()): score+=15
    return score

# パターンは、既存の辺を具体的に統合する。一般文を二重に並べない。
def v5_text(f,c,mode):
    k=f['kind']; v=f['value']
    if k=='pattern' and v=='Tスクエア' and set(f['ps'])=={'月','土星','天王星'}:
        return {'甘口':('安心と自由の両方を大切に','身近な人とのつながりも自分の時間も大切にしやすい。気持ちを落ち着けられる距離を見つけることが持ち味につながります。'), '普通':('近づきたいのに、一人にもなりたい','安心できる関係を求めながら、踏み込まれすぎると距離を取りたくなることも。弱音を見せることにも慎重で、周囲には何を考えているのか分かりにくく映る場合があります。'), '辛口':('気持ちを抱えたまま距離を置きがち','助けを求める前に自分で気持ちを整理しようとする一方、親しい人に干渉されると離れたくなることも。必要な距離を言葉にできると、すれ違いを減らせそうです。')}[mode]
    if k=='v4combo':
        _,_,t,a,b,d=v
        # 見出しは本文に対応した独自のもの。モードで無理に変更しない。
        return t,{'甘口':a,'普通':b,'辛口':d}[mode]
    if k=='aspect':
        pair,ang=v; plus,minus,g,b=V4_PAIRS[pair]
        if c==5 and ang==0: return minus,b
        if ang==0: return (minus,b) if mode=='辛口' else (plus,g) if mode=='甘口' else (plus,g+b)
        if ang==60: return plus,g if mode!='辛口' else g+'その力を使う機会も、自分から作っていきたいところ。'
        if ang==120: return plus,g if mode!='辛口' else g+'慣れた方法だけに頼らず、必要に応じて別のやり方も選びたいところ。'
        if ang==90: return (plus+'につながる工夫',b+g) if mode=='甘口' else (minus,b+g) if mode=='普通' else (minus,b)
        if ang==180: return (plus+'との折り合い',b+g) if mode=='甘口' else (minus,b)
    if k=='planet' and c==5:
        p,s,j=v; _,bad=NATAL_DAILY[s][j]; t=V4_SIGN_HEADS[s][j]
        return t if len(t)<len(bad.rstrip('。')) else bad.rstrip('。'),bad
    return v4_text(f,c,mode)

def v5_select(data):
    rows=v4_features(data)
    ranked={c:[f for f in rows if v5_score(f,c)>0] for c in range(7)}
    chosen={c:[] for c in range(7)}; used=set(); used_tags=set()
    def ids(f): return {f['id'],*f.get('parts',())}
    def rank(f,c): return (v5_score(f,c)-35*len(v5_tags(f,c)&used_tags),f['id'])
    # 恋愛・仕事の固有の解釈を先に確保し、基本性格の強い分布も保持。
    for c in (0,1,2,3,4,5,6):
        candidates=[f for f in ranked[c] if not ids(f)&used]
        if not candidates: continue
        main=max(candidates,key=lambda f:rank(f,c)); chosen[c]=[main]
        used.update(ids(main)); used_tags.update(v5_tags(main,c))
    # 補足は意味の重複がなく、主役と天体または全体分布で関係がある場合だけ。
    for c in range(7):
        if not chosen[c]: continue
        main=chosen[c][0]
        if main['kind'] in ('v4combo','pattern'): continue
        candidates=[f for f in ranked[c] if f['kind']=='planet' and not ids(f)&used and not v5_tags(f,c)&used_tags and (set(main['ps'])&set(f['ps']) or (c==0 and main['kind'] in ('distribution','shape')))]
        if candidates:
            extra=max(candidates,key=lambda f:rank(f,c)); chosen[c].append(extra); used.update(ids(extra)); used_tags.update(v5_tags(extra,c))
    return chosen

import re as _v5_re

def _v5_sentences(body):
    return [s.strip() for s in _v5_re.findall(r'[^。！？\n]+[。！？]?',body) if s.strip()]

def natal_v5_readings(data):
    selected=v5_select(data); readings={}; trace={}; seen={m:set() for m in V2_MODES}
    for c,cat in enumerate(V2_CATS):
        fs=selected[c]; readings[cat]={}; trace[cat]=[]
        for f in fs:
            trace[cat].append(dict(rule=f['id'],source=f['source'],kind=f['kind'],score=round(v5_score(f,c),2),tags=sorted(v5_tags(f,c)),relation=f['value'][1] if f['kind']=='v4combo' else None))
        for mode in V2_MODES:
            if not fs:
                t=cat+'の解釈材料が不足'; b='他の項目と異なる確定した解釈材料が少ないため、詳しい記述は控えます。'
            else:
                t,b=v5_text(fs[0],c,mode)
                if len(fs)>1:
                    _,extra=v5_text(fs[1],c,mode); b+='\n\n'+extra
                # 同一項目内の完全一致文は除く。意味の重複は選択段階で抑える。
                sentences=list(dict.fromkeys(_v5_sentences(b)))
                b='\n\n'.join(''.join(sentences[i:i+2]) for i in range(0,len(sentences),2))
            if t in seen[mode]: t=cat+'：'+t
            seen[mode].add(t)
            readings[cat][mode]={'title':t,'body':b}
    return readings,trace

def natal_all_readings(data):
    return natal_v5_readings(data)

# v5.1: 項目に合う具体的な解釈だけを採用する。
_v5_score_before_context=v5_score
_v5_text_before_context=v5_text

def v5_score(f,c):
    score=_v5_score_before_context(f,c)
    if score<=0: return score
    k=f['kind']; ps=set(f['ps'])
    if c==1 and k=='aspect' and '金星' not in ps and not (ps=={'月','火星'} or ps=={'月','土星'} or ps=={'月','天王星'} or ps=={'月','海王星'}): return -1000
    if c==1 and k=='planet' and ps not in ({'金星'},{'月'}): return -1000
    if c==6 and k=='pattern' and ('金星' in ps or f['value'] in ('Tスクエア','グランドクロス')): return -1000
    if c==3 and k=='aspect' and '水星' in ps and ps&{'火星','天王星','土星'}: score-=8
    if c==2 and k=='planet' and '土星' in ps: return -1000
    if k=='pattern' and c in (4,6) and any(v5_score(x,c)<=0 for x in f.get('legs',())): score-=25
    return score

V5_COMMUNICATION={
 frozenset(('水星','火星')):('話が進むのが早い','話し合いでは、考えを行動や具体的な提案につなげやすい。','結論が気になると、相手がまだ説明している途中で答えを出したくなることも。'),
 frozenset(('水星','天王星')):('会話の切り口が独特','会話の中で、人が思いつかなかった見方や別の話題を出しやすい。','自分の中では話がつながっていても、途中の説明を省くと相手には唐突に聞こえることも。'),
 frozenset(('水星','土星')):('曖昧な話はそのままにしない','話を聞くときは、内容を整理しながら曖昧な部分を確かめる傾向。','言葉の意味を細かく確かめるうちに、相手には質問が多いと感じられる場合も。')}

def v5_text(f,c,mode):
    if c==3 and f['kind']=='aspect':
        pair,ang=f['value']
        if pair in V5_COMMUNICATION:
            t,g,b=V5_COMMUNICATION[pair]
            if ang in (90,180): return t,b if mode!='甘口' else b+g
            if ang==0: return t,b if mode=='辛口' else g+b if mode=='普通' else g
            return t,g
    return _v5_text_before_context(f,c,mode)

# v6: 同じ根拠を使い、単独配置でもモードごとの焦点を区別する。
# 以下は既存の象徴解釈を日常の言葉へ翻訳した独自の仮説。
V6_ACTIONS = {
 '即断':('迷う時間を減らす','判断を早める','判断の速さに頼りすぎない'),
 '感情反応':('気持ちを行動の力に','気持ちが態度に出る','反応する前に一呼吸'),
 '継続':('積み重ねが武器になる','続けることに強い','続けることと見直すことは別'),
 '安心':('心地よさを育てる','安心できることが大切','慣れたものだけに頼らない'),
 '確認':('細かな違いが見える','気になる点は確かめたい','確認の終わりを決めておく'),
 '変化抵抗':('安定を守る力','変化には時間が必要','慣れた方法を守りすぎない'),
 '好奇心':('興味が世界を広げる','興味の先にまた興味','手を広げる前に優先順位'),
 '感情整理':('言葉で気持ちを整える','考えることで気持ちを整理','考えすぎて本音を見失わない'),
 '伝達':('伝える工夫が得意','伝え方に個性が出る','伝えることと聞くことの両立'),
 '会話':('会話が距離を縮める','話が合うことは大事','会話の楽しさだけで決めない'),
 '保護':('大切な人を支える','身近な人に力を注ぐ','相手の分まで背負わない'),
 '共感':('気持ちをくみ取る力','相手の気持ちも考える','自分の気持ちも置き去りにしない'),
 '感情抑制':('気持ちを整える力','感情を内にしまいやすい','我慢と自制は別もの'),
 '自己表現':('自分らしさが魅力','表現することが活力に','評価だけを目的にしない'),
 '自己評価':('自分を高める意識','自分への評価が気になる','自分に厳しすぎない'),
 '特別感':('好意を豊かに表現','特別な関係に惹かれる','特別扱いだけを愛情の基準にしない'),
 '競争':('挑戦するほど力が出る','自分の力を試したい','勝つ必要のない場面もある'),
 '改善':('不便を便利に変える力','改善点が目に入る','改善することが目的にならないように'),
 '気遣い':('気遣いを形にできる','さりげない気遣いが大事','気を使いすぎない関係を'),
 '調和':('折り合いを見つける力','双方の納得を大切に','全員の納得を待ちすぎない'),
 '探究':('背景まで調べる力','表面だけでは納得しない','調べることにも区切りを'),
 '信頼':('時間をかけて信頼を築く','信頼できるかが重要','慎重さで機会を逃さない'),
 '執着':('深く関わる力','簡単には手放せない','こだわりと執着の境目'),
 '集中':('深く集中できる','本気になると一直線','引き際も大切'),
 '独立':('自分で道を選べる','自分の判断を大切に','自分の判断だけに頼らない'),
 '全体像':('全体から答えを見つける','まず全体像を知りたい','細かな条件も見落とさない'),
 '距離感':('互いの自由を尊重','心地よい距離が必要','距離を取る理由も伝える'),
 '拡大':('可能性を広げる力','次の可能性に目が向く','広げる前に足元を確認'),
 '計画':('考えを形にできる','実現できるかを考える','計画だけで終わらない'),
 '発想':('違う見方を発見できる','別の角度から考える','発想の途中も共有する'),
 '改革':('新しい方法を見つける','今のやり方を見直したい','変えること自体が目的にならないように'),
 '感受性':('繊細な感覚が持ち味','雰囲気まで受け取る','周りの気分と自分の気分を分ける'),
 '想像':('イメージを広げる力','想像から考えが広がる','想像と事実は分けておく'),
 '目的':('意味を感じることに力を注ぐ','納得できる目的が必要','目的を見失わないように'),
 '恋の速度':('好意を素直に表現','気持ちが動くと早い','恋の勢いだけで決めない'),
}
# 単独の星座配置は、個々の天体の既存の行動文を保持。
# 新しい見出しはその意味タグの範囲から選び、複合配置は従来の具体文を維持。
_v6_old_text=v5_text

def v5_text(f,c,mode):
    k=f['kind']; v=f['value']; idx=V2_MODES.index(mode)
    if k=='planet' and not (c==3 and v[0]=='金星'):
        p,s,j=v; good,bad=NATAL_DAILY[s][j]; tag=V5_SIGN_TAGS[s][j]
        heads=V6_ACTIONS.get(tag)
        if heads:
            if c==5:
                return (heads[2],bad+good) if mode=='甘口' else (bad.split('。')[0],bad) if mode=='普通' else (heads[2],bad)
            if mode=='甘口': return heads[0],good
            if mode=='辛口': return heads[2],bad
            return V4_SIGN_HEADS[s][j],good+bad
    if k=='aspect' and not (c==3 and v[0] in V5_COMMUNICATION):
        pair,ang=v; plus,minus,g,b=V4_PAIRS[pair]
        if ang in (60,120):
            # 調和角から緊張角の弱点を断定しない。
            if mode=='甘口': return plus,g
            if mode=='普通': return plus,g+('意識して試す機会を増やすほど、この持ち味を活かせそうです。' if ang==60 else '慣れた場面では、あまり意識せずに発揮しやすい持ち味です。')
            return ('活かしたい力：'+plus),g+('機会を待つだけでは、この力を使わずに終わることも。' if ang==60 else '自然にできることでも、状況に合う方法かは確かめたいところ。')
        if ang==0: return (plus,g) if mode=='甘口' else (minus,b) if mode=='辛口' else (plus,g+b)
        if ang==90: return (plus+'への手がかり',b+g) if mode=='甘口' else (minus,b+g) if mode=='普通' else (minus,b)
        if ang==180: return (plus+'への手がかり',b+g) if mode=='甘口' else (minus,b) if mode=='普通' else (minus,b+' どちらか一方に偏らず、折り合いを探すことが課題になりそうです。')
    if k=='v4combo':
        _,_,title,a,b,d=v
        # 個別に執筆された本文はそのまま。辛口の見出しだけは本文の冒頭を使う。
        if mode=='辛口':
            h=d.split('。')[0]
            if len(h)<=30: title=h
        return title,{'甘口':a,'普通':b,'辛口':d}[mode]
    return _v6_old_text(f,c,mode)

def natal_v6_readings(data):
    return natal_v5_readings(data)

def natal_all_readings(data):
    return natal_v6_readings(data)


# === Original notebook cell 27 ===
#@title natal 最新解釈辞書（内蔵・編集不要）
NATAL_BOOK_PACKED = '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'


# === Original notebook cell 28 ===
#@title natal 辞書連携・5項目総合解釈
import json, zlib, base64, re
from html import escape
NATAL_CATEGORIES = ['基本性格','恋愛傾向','仕事・適性','強み・才能','弱点・課題']
NATAL_MODES = ['甘口','普通','辛口']
NATAL_BOOK = json.loads(zlib.decompress(base64.b64decode(NATAL_BOOK_PACKED)))
NATAL_ELEM = dict(zip(signs,['火','地','風','水']*3))

def _natal_condition(cond,data,asp):
    if cond.startswith('aspect('):
        if data['unknown']: return False
        a,b,angles=re.fullmatch(r'aspect\(([^,]+),([^;]+);([0-9/]+)\)',cond).groups()
        return any((frozenset((a,b)),int(x)) in asp for x in angles.split('/'))
    if cond.startswith('sign('):
        a,b=re.fullmatch(r'sign\(([^,]+),([^,]+)\)',cond).groups()
        return data['signs'].get(a)==b
    if cond.startswith('hemisphere('):
        side,n=re.fullmatch(r'hemisphere\(([^;]+);min=(\d+)\)',cond).groups()
        return not data['unknown'] and data['counts'][side]>=int(n)
    raise ValueError('未対応の辞書条件: '+cond)

def _natal_candidates(data):
    asp={(frozenset((a,b)),angle):off for a,b,angle,off in data['aspects']} if not data['unknown'] else {}
    sig=data['signs']; rows=[]
    def add(id,cats,title,n,s,h,kind,score,tags='',ps=(),conditions=()):
        assert title and n and s and h, id
        rows.append(dict(id=id,cats=cats.split('／'),title=title,body={'普通':n,'甘口':s,'辛口':h},kind=kind,score=score,tags=set(re.split('[・／、]',tags))-{''},ps=set(ps),conditions=conditions))
    for r in NATAL_BOOK['アスペクト225']:
        id,a,b,angle,_,orb_,status,cat,tags,_,title,n,s,h,*_=r
        if not status.startswith('文体改訂済'): continue
        off=asp.get((frozenset((a,b)),angle))
        if off is not None and off<=orb_:
            add(id,cat,title,n,s,h,'aspect',80+10*(1-off/orb_),tags,[a,b],(f'aspect({a},{b};{angle})',))
    for r in NATAL_BOOK['複合解釈21']:
        id,cat,rel,c1,c2,title,n,s,h,note,status,*_=r
        if not status.startswith('文体改訂済'): continue
        if all(_natal_condition(c,data,asp) for c in (c1,c2)):
            # 明確な補完配置がある場合は、この複合文の断定的な採用を控える。
            if id=='C001' and any((frozenset(('月','土星')),a) in asp for a in (60,120)): continue
            if id=='C002' and any((frozenset(('太陽','土星')),a) in asp for a in (0,90,180)): continue
            if id=='C003' and any((frozenset(p),a) in asp for p in [('金星','土星'),('水星','土星')] for a in (60,120)): continue
            ps=[p for p in planets if p in c1 or p in c2]
            add(id,cat,title,n,s,h,'combo',110,rel,ps,(c1,c2))
    for r in NATAL_BOOK['天体×星座120']:
        id,p,sign,cat,tags,title,n,s,h,cond,status,*_=r
        if status.startswith('新規原稿') and sig.get(p)==sign:
            add(id,cat,title,n,s,h,'sign',55,tags,[p],(f'sign({p},{sign})',))
    if '太陽' in sig and '月' in sig:
        for r in NATAL_BOOK['太陽月の統合16']:
            id,a,b,title,n,s,h,*_=r
            if (a,b)==(NATAL_ELEM[sig['太陽']],NATAL_ELEM[sig['月']]):
                add(id,'基本性格',title,n,s,h,'balance',58,'価値観・感情',['太陽','月'])
    if not data['unknown']:
        for r in NATAL_BOOK['ASC12']:
            id,sign,tags,title,n,s,h,*_=r
            if sign==data['asc']:
                add(id,'基本性格',title,n,s,h,'asc',64,tags,[],(f'ASC({sign})',))
        c=data['counts']; v='上' if c['上']>=7 else '下' if c['下']>=7 else '均衡'; x='左' if c['左']>=7 else '右' if c['右']>=7 else '均衡'
        for r in NATAL_BOOK['分布8']:
            id,a,b,title,n,s,h,*_=r
            if (a,b)==(v,x): add(id,'基本性格',title,n,s,h,'distribution',68,'分布',[],(f'分布({v},{x})',))
    return rows

def natal_all_readings(data):
    rows=_natal_candidates(data)
    picked={c:[] for c in NATAL_CATEGORIES}; used=set(); usedtitles=set(); usedtags=set()
    def rank(r,cat):
        # 同じ意味を繰り返しにくくし、複合条件・タイトな角度を優先する。
        score=r['score']-9*len(r['tags']&usedtags)
        if r['kind']=='sign':
            p=next(iter(r['ps']))
            score+= {'恋愛傾向':{'金星':12},'仕事・適性':{'火星':10,'水星':8},'強み・才能':{'木星':12,'火星':6},'弱点・課題':{'土星':12}}.get(cat,{}).get(p,0)
        return (-score,r['id'])
    def choose(cat, candidates):
        opts=[r for r in candidates if r['id'] not in used and r['title'] not in usedtitles]
        if not opts: return None
        r=min(opts,key=lambda r:rank(r,cat)); picked[cat].append(r); used.add(r['id']); usedtitles.add(r['title']); usedtags.update(r['tags']); return r
    basic=[r for r in rows if '基本性格' in r['cats']]
    # 基本性格: 具体的な複合解釈、太陽/月の関係、対人、分布の順に独立した材料を選ぶ。
    main=choose('基本性格',[r for r in basic if r['kind']=='combo'])
    direct=[r for r in basic if r['kind']=='aspect' and r['ps']=={'太陽','月'}]
    core=choose('基本性格',direct or [r for r in basic if r['kind']=='balance'])
    if main is None and core is None:
        choose('基本性格',[r for r in basic if r['kind']=='sign' and r['ps']=={'太陽'}])
    # 一つの星座にしかない具体的な行動を補足する。
    covered=set().union(*(r['ps'] for r in picked['基本性格'])) if picked['基本性格'] else set()
    focus=[r for r in basic if r['kind']=='aspect' and r['ps']!={'太陽','月'} and not r['ps'].issubset(covered)]
    if not focus:
        focus=[r for r in basic if r['kind']=='sign' and r['ps'] in ({'太陽'},{'月'}) and not (main and r['ps']<=main['ps'])]
    choose('基本性格',focus)
    # 人間関係: 水星の具体的な解釈、またはASCの印象。
    if not any('水星' in r['ps'] for r in picked['基本性格']):
        choose('基本性格',[r for r in basic if r['kind']=='asc' or (r['kind'] in ('aspect','sign') and '水星' in r['ps'])])
    # 左右上下の組み合わせを反映。偏りを条件とする複合文と同じ軸は重ねない。
    if not any(any(c.startswith('hemisphere(') for c in r['conditions']) for r in picked['基本性格']):
        choose('基本性格',[r for r in basic if r['kind']=='distribution'])
    # 恋愛・仕事・強み・弱点はそれぞれ固有の文章から選ぶ。星座辞書の兼用は同一IDを再利用しない。
    for cat in NATAL_CATEGORIES[1:]:
        choose(cat,[r for r in rows if cat in r['cats']])
    readings={}; trace={}; seen={m:set() for m in NATAL_MODES}
    for cat in NATAL_CATEGORIES:
        selected=picked[cat]; trace[cat]=[{'id':r['id'],'kind':r['kind'],'conditions':list(r['conditions'])} for r in selected]
        title=selected[0]['title'] if selected else '確定できる解釈材料が少ない'
        readings[cat]={}
        for mode in NATAL_MODES:
            paras=[]
            for r in selected:
                parts=[]
                for sentence in re.findall(r'[^。！？\n]+[。！？]?',r['body'][mode]):
                    key=sentence.strip().rstrip('。！？')
                    if key and key not in seen[mode]:
                        seen[mode].add(key); parts.append(sentence.strip())
                if parts: paras.append(''.join(parts))
            body='\n\n'.join(paras) if paras else '現在の解釈辞書では、この項目を詳しく読み解ける確定材料が不足しています。'
            readings[cat][mode]={'title':title,'body':body}
    return readings,trace

# 既存の5項目UI（CSS、独立ボタン、基本性格を初期展開）を使用。
# 詳細画面から天体分布を移し、結果の「あなたへのメッセージ」の最上段に配置。
if '_natal_base_individual' not in globals():
    _natal_base_individual=natal_individual_reading

def insert_distribution(detail,data):
    return detail

def natal_individual_reading(data):
    base = _natal_base_individual(data)
    dist = natal_distribution_html(data).replace(
        '星の配置から読み解くあなたの傾向', ''
    )

    if data['unknown']:
        dist = '<p style="font-size:14px;line-height:1.9;padding:16px 0">出生時刻が不明なため、天体の分布は判定していません。</p>'

    block = '<details class="natal-category natal-distribution-category" open><summary><span class="natal-category-name">星の配置から読むあなたの傾向</span></summary>' + dist + '</details>'

    return base.replace(
        '<details class="natal-category"',
        block + '<details class="natal-category"',
        1
    )

print('解釈辞書を読み込みました：5項目・3モード共通タイトル')

# === Original notebook cell 29 ===
#@title natal 起動前の動作確認
for _case in [(2000,1,1,12,0,False,'福岡県'),(2000,1,10,12,0,False,'福岡県'),(2000,1,1,12,0,True,'福岡県')]:
    _res,_detail,_html,_data,*_ = create_natal_complete(*_case)
    _r,_trace=natal_all_readings(_data)
    assert list(_r)==NATAL_CATEGORIES
    assert _html.count('class="natal-reading-panel')==15
    assert _html.count('星の配置から読むあなたの傾向')==1
    assert '天体の分布' not in _detail
    assert 'data:image/png;base64,' in _res and 'data:image/png;base64,' in _detail
    assert all(len(set(x['title'] for x in v.values()))==1 for v in _r.values())
    assert (_r,_trace)==natal_all_readings(_data)
    if _case[5]:
        assert all(r['kind'] in ('sign','balance') for v in _trace.values() for r in v)
print('起動前テスト：3件・15項目・45パネル正常')


# === Original notebook cell 30 ===
#@title natal 旧起動コード（停止）

# 起動処理は最後のセルに統合

# === Original notebook cell 31 ===
#@title natal ダークモード・スマホ入力改善

from getpass import getpass
import os

# プルダウンの文字検索を無効化
for field in [y, m, d, h, mi, place]:
    field.filterable = False
    field.allow_custom_value = False

# 時刻不明から戻したときも文字検索を無効化
def natal_mobile_time_reset(is_unknown):
    if is_unknown:
        return (
            gr.update(value=12, interactive=False, filterable=False),
            gr.update(value=0, interactive=False, filterable=False)
        )
    return (
        gr.update(interactive=True, filterable=False),
        gr.update(interactive=True, filterable=False)
    )

with demo:
    unknown.change(
        fn=natal_mobile_time_reset,
        inputs=[unknown],
        outputs=[h, mi]
    )

# ダークモードの表示修正
mobile_css = css + """
.gradio-container {
    color-scheme: light !important;
    --body-text-color: #302E2B !important;
    --body-text-color-subdued: #70695F !important;
    --background-fill-primary: #EAE3D8 !important;
    --background-fill-secondary: #F7F4EE !important;
}

.gradio-container table,
.gradio-container thead,
.gradio-container tbody,
.gradio-container tr,
.gradio-container th,
.gradio-container td {
    color: #302E2B !important;
    -webkit-text-fill-color: #302E2B !important;
    border-color: #B8AFA1 !important;
    background-color: transparent !important;
    opacity: 1 !important;
}

.gradio-container table * {
    color: #302E2B !important;
    -webkit-text-fill-color: #302E2B !important;
}

.gradio-container h1,
.gradio-container h2,
.gradio-container h3,
.gradio-container h4,
.gradio-container summary {
    color: #48566B !important;
    -webkit-text-fill-color: #48566B !important;
}

.natal-reading-headline,
.natal-reading-body {
    color: #302E2B !important;
    -webkit-text-fill-color: #302E2B !important;
}

.natal-field input {
    color: #302E2B !important;
    -webkit-text-fill-color: #302E2B !important;
    caret-color: transparent !important;
}
"""

# プルダウンのスクロール・スマホ入力改善

mobile_js = r"""
() => {

    function fixInputs() {
        document.querySelectorAll('.natal-field input')
            .forEach(input => {
                input.setAttribute('inputmode', 'none');
                input.setAttribute('readonly', 'readonly');
            });
    }

    function adjustDropdown(field, value) {
        const options = Array.from(
            field.querySelectorAll('[role="option"], li')
        ).filter(el => el.getClientRects().length > 0);

        const selected = options.find(el =>
            el.textContent.trim() === value
        );

        if (!selected) return;

        let parent = selected.parentElement;

        while (parent && field.contains(parent)) {

            if (parent.scrollHeight > parent.clientHeight + 2) {
                parent.scrollTop +=
                    selected.getBoundingClientRect().top -
                    parent.getBoundingClientRect().top;
                return;
            }

            parent = parent.parentElement;
        }
    }

    document.addEventListener('pointerdown', event => {

        fixInputs();

        const field = event.target.closest('.natal-field');
        if (!field) return;

        const input = field.querySelector('input');
        if (!input) return;

        const value = input.value.trim();

        if (!/^\d+$/.test(value)) return;

        if (field.querySelector('[role="option"], li')) return;

        [50, 100, 200].forEach(delay => {
            setTimeout(() => adjustDropdown(field, value), delay);
        });

    }, true);

    fixInputs();

    const observer = new MutationObserver(fixInputs);

    observer.observe(document.body, {
        childList: true,
        subtree: true
    });
}
"""

print("ダークモード・スマホ入力改善：完了")

# === Original notebook cell 32 ===
#@title natal 星のアニメーション追加（D）

natal_orbit_css = """
.natal-title {
    position: relative !important;
    isolation: isolate;
    overflow: visible !important;
}

.natal-orbit-layer {
    position: absolute;
    width: 264px;
    height: 120px;
    max-width: 100%;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
    pointer-events: none;
    overflow: visible;
}

.natal-orbit-rear {
    z-index: -1;
}

.natal-orbit-front {
    z-index: 1;
}

@media (prefers-reduced-motion: reduce) {
    .natal-orbit-layer {
        display: none !important;
    }
}
"""

natal_orbit_js = r"""
() => {

    const ns = "http://www.w3.org/2000/svg";
    const active = new Map();

    const duration = 3500;
    const rx = 109;
    const ry = 35;
    const tail = Math.PI * 2 * 0.23;

    function point(a) {
        return [
            132 + rx * Math.cos(a),
            60 + ry * Math.sin(a)
        ];
    }

    function createLayer(title, name) {
        const svg = document.createElementNS(ns, "svg");
        svg.setAttribute("viewBox", "0 0 264 120");
        svg.setAttribute("aria-hidden", "true");
        svg.setAttribute("class", "natal-orbit-layer " + name);

        const group = document.createElementNS(ns, "g");
        group.setAttribute("transform", "rotate(-20 132 60)");

        svg.appendChild(group);
        title.appendChild(svg);

        return group;
    }

    function setup(title) {

        if (active.has(title)) return;

        const rear = createLayer(title, "natal-orbit-rear");
        const front = createLayer(title, "natal-orbit-front");

        const layers = [rear, front];

        const stars = ["#48566B", "#B49A40"].map((color, k) => {

            const segments = [];

            for (let j = 0; j < 32; j++) {

                const line = document.createElementNS(ns, "path");

                line.setAttribute("fill", "none");
                line.setAttribute("stroke", color);
                line.setAttribute("stroke-width", "0.7");
                line.setAttribute("stroke-linecap", "round");

                line.setAttribute(
                    "opacity",
                    Math.pow(1 - j / 32, 1.6) * 0.85
                );

                rear.appendChild(line);
                segments.push(line);
            }

            const star = document.createElementNS(ns, "path");

            star.setAttribute(
                "d",
                "M0 -4 Q0.8 -0.8 4 0 Q0.8 0.8 0 4 " +
                "Q-0.8 0.8 -4 0 Q-0.8 -0.8 0 -4 Z"
            );

            star.setAttribute("fill", color);

            rear.appendChild(star);

            return {segments, star, k};
        });

        active.set(title, {layers, stars});
    }

    function scan() {
        document.querySelectorAll(".natal-title")
            .forEach(setup);

        for (const title of active.keys()) {
            if (!title.isConnected) active.delete(title);
        }
    }

    function animate(time) {

        const angle = time / duration * Math.PI * 2;

        for (const [title, item] of active) {

            if (!title.isConnected || !title.getClientRects().length) {
                continue;
            }

            const {layers, stars} = item;

            for (const {segments, star, k} of stars) {

                const a = angle + k * Math.PI;

                segments.forEach((line, j) => {

                    const p = a - j * tail / 32;
                    const q = a - (j + 1) * tail / 32;

                    const x = point(p);
                    const y = point(q);

                    line.setAttribute(
                        "d",
                        `M${x[0]} ${x[1]} L${y[0]} ${y[1]}`
                    );

                    const layer = layers[
                        Math.sin((p + q) / 2) > 0 ? 1 : 0
                    ];

                    if (line.parentNode !== layer) {
                        layer.appendChild(line);
                    }
                });

                const pos = point(a);

                star.setAttribute(
                    "transform",
                    `translate(${pos[0]} ${pos[1]}) scale(${k === 1 ? 0.72 : 1})`
                );

                const layer = layers[Math.sin(a) > 0 ? 1 : 0];

                if (star.parentNode !== layer) {
                    layer.appendChild(star);
                }
            }
        }

        requestAnimationFrame(animate);
    }

    scan();

    const observer = new MutationObserver(records => {

        const needsScan = records.some(record =>
            Array.from(record.addedNodes).some(node =>
                node.nodeType === 1 &&
                (
                    node.matches?.(".natal-title") ||
                    node.querySelector?.(".natal-title")
                )
            )
        );

        if (needsScan) scan();
    });

    observer.observe(document.body, {
        childList: true,
        subtree: true
    });

    requestAnimationFrame(animate);
}
"""

# 現在のスマホ対応を維持する
natal_final_css = mobile_css + natal_orbit_css

natal_base_js = mobile_js

natal_final_js = (
    "() => {\n"
    "const base = (" + natal_base_js + ");\n"
    "base();\n"
    "const orbit = (" + natal_orbit_js + ");\n"
    "orbit();\n"
    "}"
)

print("natal 星のアニメーション：追加完了")

# === Original notebook cell 33 ===
# Use the corresponding-source archive prepared during this deployment's build.
_natal_zip = BASE_DIR / 'dist' / 'natal-source.zip'
if not _natal_zip.is_file():
    raise RuntimeError('Source archive missing. Run python build.py before startup.')
# 最後に作成された既存のhome内にだけ追記。計算・イベントを変更しない。
with demo:
    with home:
        with gr.Column(elem_classes=["natal-license-group"]):
            gr.HTML("Powered by Swiss Ephemeris", elem_classes=["natal-license-credit"])
            gr.DownloadButton("Source Code & License", value=str(_natal_zip), elem_classes=["natal-license-download"])

natal_final_css += """
.natal-license-group {
    gap: 2px !important;
    margin: 0 auto 12px !important;
    padding: 0 !important;
}
.natal-license-credit, .natal-license-credit * {
    font-size: 10px !important;
    line-height: 1.6 !important;
    text-align: center !important;
    color: #70695F !important;
    -webkit-text-fill-color: #70695F !important;
}
.natal-license-credit {
    margin: 0 !important;
    padding: 0 !important;
    min-height: 0 !important;
}
.natal-license-download {
    display: block !important;
    width: fit-content !important;
    min-width: 0 !important;
    min-height: 0 !important;
    margin: 0 auto !important;
    padding: 0 !important;
    border: none !important;
    background: transparent !important;
    box-shadow: none !important;
    font-size: 10px !important;
    line-height: 1.6 !important;
    color: #70695F !important;
    text-align: center !important;
    text-decoration: underline !important;
}
.natal-license-download * { font-size: 10px !important; }
"""
print("ライセンス表示・配布ソースの準備完了")


# === Original notebook cell 34 ===
#@title natal 最終起動

import os

os.environ["GRADIO_DEBUG"] = "0"

password = os.environ.get("NATAL_PASSWORD")

if not password:
    raise ValueError("シークレットにパスワードを設定してください")

# 入力欄を基準とした自動中央揃え

natal_align_js = r"""
() => {

    function alignFields() {

        document.querySelectorAll(".natal-input-row")
            .forEach(row => {

                const input = row.querySelector(
                    ".natal-field input"
                );

                if (!input || !input.getClientRects().length) return;

                const rect = input.getBoundingClientRect();
                const center = rect.top + rect.height / 2;

                row.querySelectorAll(
                    ".natal-label, .natal-unknown"
                ).forEach(element => {

                    element.style.setProperty(
                        "transform", "none", "important"
                    );

                    const target =
                        element.querySelector(".prose p") ||
                        element.querySelector("p") ||
                        element.querySelector("label") ||
                        element;

                    const r = target.getBoundingClientRect();

                    if (!r.height) return;

                    const offset = center -
                        (r.top + r.height / 2);

                    element.style.setProperty(
                        "transform",
                        `translateY(${offset}px)`,
                        "important"
                    );
                });
            });
    }

    let frame = 0;

    function schedule() {
        cancelAnimationFrame(frame);
        frame = requestAnimationFrame(alignFields);
    }

    const observer = new MutationObserver(schedule);

    observer.observe(document.body, {
        childList: true,
        subtree: true
    });

    window.addEventListener("resize", schedule);
    window.addEventListener("orientationchange", schedule);

    if (document.fonts) {
        document.fonts.ready.then(schedule);
    }

    schedule();

    setTimeout(schedule, 300);
    setTimeout(schedule, 1000);
}
"""

natal_launch_js = (
    "() => {\n"
    "const original = (" + natal_final_js + ");\n"
    "original();\n"
    "const align = (" + natal_align_js + ");\n"
    "align();\n"
    "}"
)

demo.close()
demo.share_url = None

demo.launch(
    share=False,
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", "10000")),
    inline=False,
    debug=False,
    prevent_thread_lock=False,
    css=natal_final_css,
    js=natal_launch_js,
    auth=("natal", password),
    show_error=True
)
