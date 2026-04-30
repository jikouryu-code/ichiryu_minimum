import streamlit as st
from datetime import datetime, time

# =========================
# 基本設定
# =========================
st.set_page_config(page_title="四柱推命ミニマム", layout="wide")

st.title("四柱推命ミニマム｜宿命の起点")
st.markdown("---")

tenkan = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
chishi = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

tsuhen_list = [
    "比肩", "劫財", "食神", "傷官", "偏財",
    "正財", "偏官", "正官", "偏印", "印綬", "不明"
]

juniun_list = [
    "長生", "沐浴", "冠帯", "建禄", "帝旺", "衰",
    "病", "死", "墓", "絶", "胎", "養", "不明"
]


# =========================
# 計算関数
# =========================
def get_year_kanshi(year):
    index = (year - 4) % 60
    return tenkan[index % 10] + chishi[index % 12]


def get_day_kanshi(date):
    base = datetime(1900, 1, 1).date()
    diff = (date - base).days
    index = diff % 60
    return tenkan[index % 10] + chishi[index % 12]


def get_main_zokan(shi):
    zokan = {
        "子": "癸", "丑": "己", "寅": "甲", "卯": "乙",
        "辰": "戊", "巳": "丙", "午": "丁", "未": "己",
        "申": "庚", "酉": "辛", "戌": "戊", "亥": "壬",
    }
    return zokan.get(shi, "")


def get_tsuhen(day_kan, target_kan):
    table = {
        "甲": {"甲": "比肩", "乙": "劫財", "丙": "食神", "丁": "傷官", "戊": "偏財", "己": "正財", "庚": "偏官", "辛": "正官", "壬": "偏印", "癸": "印綬"},
        "乙": {"乙": "比肩", "甲": "劫財", "丁": "食神", "丙": "傷官", "己": "偏財", "戊": "正財", "辛": "偏官", "庚": "正官", "癸": "偏印", "壬": "印綬"},
        "丙": {"丙": "比肩", "丁": "劫財", "戊": "食神", "己": "傷官", "庚": "偏財", "辛": "正財", "壬": "偏官", "癸": "正官", "甲": "偏印", "乙": "印綬"},
        "丁": {"丁": "比肩", "丙": "劫財", "己": "食神", "戊": "傷官", "辛": "偏財", "庚": "正財", "癸": "偏官", "壬": "正官", "乙": "偏印", "甲": "印綬"},
        "戊": {"戊": "比肩", "己": "劫財", "庚": "食神", "辛": "傷官", "壬": "偏財", "癸": "正財", "甲": "偏官", "乙": "正官", "丙": "偏印", "丁": "印綬"},
        "己": {"己": "比肩", "戊": "劫財", "辛": "食神", "庚": "傷官", "癸": "偏財", "壬": "正財", "乙": "偏官", "甲": "正官", "丁": "偏印", "丙": "印綬"},
        "庚": {"庚": "比肩", "辛": "劫財", "壬": "食神", "癸": "傷官", "甲": "偏財", "乙": "正財", "丙": "偏官", "丁": "正官", "戊": "偏印", "己": "印綬"},
        "辛": {"辛": "比肩", "庚": "劫財", "癸": "食神", "壬": "傷官", "乙": "偏財", "甲": "正財", "丁": "偏官", "丙": "正官", "己": "偏印", "戊": "印綬"},
        "壬": {"壬": "比肩", "癸": "劫財", "甲": "食神", "乙": "傷官", "丙": "偏財", "丁": "正財", "戊": "偏官", "己": "正官", "庚": "偏印", "辛": "印綬"},
        "癸": {"癸": "比肩", "壬": "劫財", "乙": "食神", "甲": "傷官", "丁": "偏財", "丙": "正財", "己": "偏官", "戊": "正官", "辛": "偏印", "庚": "印綬"},
    }
    return table.get(day_kan, {}).get(target_kan, "不明")


def get_juniun_by_kan_shi(kan, shi):
    table = {
        "甲": {"亥": "長生", "子": "沐浴", "丑": "冠帯", "寅": "建禄", "卯": "帝旺", "辰": "衰", "巳": "病", "午": "死", "未": "墓", "申": "絶", "酉": "胎", "戌": "養"},
        "乙": {"午": "長生", "巳": "沐浴", "辰": "冠帯", "卯": "建禄", "寅": "帝旺", "丑": "衰", "子": "病", "亥": "死", "戌": "墓", "酉": "絶", "申": "胎", "未": "養"},
        "丙": {"寅": "長生", "卯": "沐浴", "辰": "冠帯", "巳": "建禄", "午": "帝旺", "未": "衰", "申": "病", "酉": "死", "戌": "墓", "亥": "絶", "子": "胎", "丑": "養"},
        "丁": {"酉": "長生", "申": "沐浴", "未": "冠帯", "午": "建禄", "巳": "帝旺", "辰": "衰", "卯": "病", "寅": "死", "丑": "墓", "子": "絶", "亥": "胎", "戌": "養"},
        "戊": {"寅": "長生", "卯": "沐浴", "辰": "冠帯", "巳": "建禄", "午": "帝旺", "未": "衰", "申": "病", "酉": "死", "戌": "墓", "亥": "絶", "子": "胎", "丑": "養"},
        "己": {"酉": "長生", "申": "沐浴", "未": "冠帯", "午": "建禄", "巳": "帝旺", "辰": "衰", "卯": "病", "寅": "死", "丑": "墓", "子": "絶", "亥": "胎", "戌": "養"},
        "庚": {"巳": "長生", "午": "沐浴", "未": "冠帯", "申": "建禄", "酉": "帝旺", "戌": "衰", "亥": "病", "子": "死", "丑": "墓", "寅": "絶", "卯": "胎", "辰": "養"},
        "辛": {"子": "長生", "亥": "沐浴", "戌": "冠帯", "酉": "建禄", "申": "帝旺", "未": "衰", "午": "病", "巳": "死", "辰": "墓", "卯": "絶", "寅": "胎", "丑": "養"},
        "壬": {"申": "長生", "酉": "沐浴", "戌": "冠帯", "亥": "建禄", "子": "帝旺", "丑": "衰", "寅": "病", "卯": "死", "辰": "墓", "巳": "絶", "午": "胎", "未": "養"},
        "癸": {"卯": "長生", "寅": "沐浴", "丑": "冠帯", "子": "建禄", "亥": "帝旺", "戌": "衰", "酉": "病", "申": "死", "未": "墓", "午": "絶", "巳": "胎", "辰": "養"},
    }
    return table.get(kan, {}).get(shi, "不明")


def get_auto_shinsatsu(year_kan, year_shi):
    result = []

    if year_kan in ["甲", "戊", "庚"]:
        result.append("天乙貴人")
    if year_kan in ["甲", "乙", "丙", "丁"]:
        result.append("太極貴人")
    if year_kan in ["丙", "丁", "戊"]:
        result.append("天厨貴人")
    if year_kan in ["甲", "乙", "庚", "辛"]:
        result.append("文昌貴人")
    if year_kan in ["丙", "戊", "癸"]:
        result.append("福星貴人")
    if year_shi in ["辰", "戌", "丑", "未"]:
        result.append("華蓋")
    if year_shi in ["寅", "申", "巳", "亥"]:
        result.append("駅馬")
    if year_shi in ["子", "午", "卯", "酉"]:
        result.append("桃花殺")
    if year_shi in ["丑", "未"]:
        result.append("血刃")
    if year_shi in ["寅", "申"]:
        result.append("白虎")

    return result if result else []


# =========================
# 文章生成
# =========================
def get_simple_character_text(kan, shi):
    tenkan_text = {
        "甲": "甲は、大地にしっかりと根を張り、天に向かってまっすぐ伸びていく大樹の気質を表します。自分の中に強い信念を持ち、一度決めたことを簡単には曲げない芯の強さがあります。周囲から見ると頑固に見えることもありますが、それは自分の中に守るべき軸があるからです。",
        "乙": "乙は、草花や蔓のようにしなやかに伸びていく気質を表します。強く押し切るよりも、環境に合わせながら自分の居場所を作っていく力があります。柔らかく見えても内側には粘り強さがあり、人との関係性の中で才能を開花させていきます。",
        "丙": "丙は、太陽のように周囲を明るく照らす気質を表します。存在そのものに華やかさがあり、人の気持ちを前向きにさせる力を持っています。自分では普通にしているつもりでも、自然と注目を集めやすく、場の空気を動かす役割を持っています。",
        "丁": "丁は、灯火のように静かに燃える気質を表します。派手に目立つよりも、内側に深い情熱や感性を秘めています。人の心の動きや空気を敏感に感じ取る力があり、繊細な感性を通して物事の本質を見抜いていきます。",
        "戊": "戊は、大きな山のようにどっしりと構える気質を表します。人を受け止める器があり、周囲に安心感を与える存在です。簡単には動かない安定感があり、時間をかけて信頼や立場を築いていく力を持っています。",
        "己": "己は、田畑の土のように物事を育て、形にしていく気質を表します。人や環境を整える力があり、細やかな気配りで周囲を支えます。派手さよりも実用性を大切にし、時間をかけて成果を育てていくタイプです。",
        "庚": "庚は、刀や鉱石のような強さを持つ気質を表します。決断力があり、必要な時には迷わず切り込む力があります。困難を避けるよりも突破していくタイプで、試練の中で自分の本当の強さを磨いていきます。",
        "辛": "辛は、宝石のような繊細な輝きを持つ気質を表します。美意識や感性が鋭く、物事の細部に気づく力があります。自分の価値を磨くほど輝きが増し、妥協せずに本物を求める姿勢が魅力になります。",
        "壬": "壬は、大河や海のような大きな流れを持つ気質を表します。自由な発想と広い視野を持ち、ひとつの場所にとどまるよりも大きな世界へ向かう力があります。知恵や情報を集め、それを流れに変えていく才能があります。",
        "癸": "癸は、雨や霧のように静かに浸透していく気質を表します。優しさや共感力があり、人の心に自然と寄り添う力があります。目立つよりも、必要な場所に静かに潤いを与える存在として力を発揮します。"
    }

    chishi_text = {
        "子": "子は、物事の始まりを表す地支です。まだ形になっていない可能性を内側に秘め、静かな場所から新しい流れを生み出していく力があります。",
        "丑": "丑は、時間をかけて育てる力を表します。すぐに結果が出なくても、粘り強く積み重ねることで確かな成果を生み出します。",
        "寅": "寅は、勢いと行動力を表します。新しい世界へ踏み出す力があり、挑戦の中で自分の運を開いていきます。",
        "卯": "卯は、調和と発展を表します。人との関わりの中で運が伸びやすく、柔らかな雰囲気で周囲との縁を育てます。",
        "辰": "辰は、変化と上昇を表します。眠っていた力が動き出し、大きな流れへと発展していく可能性を秘めています。",
        "巳": "巳は、洞察と再生を表します。深く考え、見えないものを感じ取りながら、自分を何度も変化させていく力があります。",
        "午": "午は、情熱と表現を表します。外へ向かって力を発揮し、自分の存在を明るく示すことで運を開いていきます。",
        "未": "未は、優しさと育成を表します。人を支え、環境を整えながら、穏やかな豊かさを育てていく力があります。",
        "申": "申は、知恵と機転を表します。状況を読み取り、柔軟に動くことで道を切り開いていく力があります。",
        "酉": "酉は、完成と洗練を表します。物事を整え、磨き上げ、形にしていく力があります。",
        "戌": "戌は、誠実さと守る力を表します。信頼や責任を大切にし、大切なものを守り抜く役割を持っています。",
        "亥": "亥は、一途さと深い情を表します。決めたことに向かってまっすぐ進み、内側に強い信念を秘めています。"
    }

    return f"""
{tenkan_text.get(kan, "")}

{chishi_text.get(shi, "")}

年柱は、家系や先祖から受け継いだ宿命の起点を示します。

ここに表れる性質は、表面的な性格ではなく、人生の根底に流れる感覚や、自然と引き寄せやすい役割として現れます。

なぜ同じようなテーマに繰り返し向き合うのか。なぜ特定の場面で力が出やすいのか。
その理由の一端が、ここに刻まれています。

ただし、この段階はあくまで入口です。

この先の具体的な読み解きは、風林火山の各巻を参照しながら組み立てることで、はじめて立体的に見えてきます。

年柱は、生まれ持った宿命の入口であり、ご先祖様から手渡された最初の鍵なのです。
"""


def make_final_report(name, year_kanshi, ten_tsuhen, chi_tsuhen, juniun, shinsatsu_text,
                      tsuhen_memo, juniun_memo, shinsatsu_memo, total_memo, ryu_memo):
    display_name = name if name else "未入力"

    return f"""
【四柱推命ミニマム｜宿命の起点】

お名前：{display_name}様
年柱：{year_kanshi}
天通変：{ten_tsuhen}
地通変：{chi_tsuhen}
十二運：{juniun}
神殺・貴人：{shinsatsu_text}

────────────────────

【通変星の解釈】
{tsuhen_memo}

【十二運の解釈】
{juniun_memo}

【神殺・貴人の解釈】
{shinsatsu_memo}

【総合解釈｜宿命の起点】
{total_memo}

【龍メモ】
{ryu_memo}

────────────────────

年柱は、ご先祖様から受け継いだ宿命の起点です。
ここに表れる力は、人生の根底に流れる感覚や、自然と引き寄せやすい役割として現れます。

通変星・十二運・神殺を重ねて読むことで、
この方が先祖から受け継いだ力、人生で活かすテーマ、現実での現れ方が見えてきます。
"""


# =========================
# 表示用パーツ
# =========================
def show_meishiki_table(name, year_kan, year_shi, ten_tsuhen, chi_tsuhen, juniun, shinsatsu_text):
    year_kanshi = year_kan + year_shi

    st.markdown("## 命式表")
    st.write(f"お名前：{name if name else '未入力'}様")

    st.markdown(f"""
<table style="width:100%; border-collapse:collapse; font-size:18px;">
<tr>
<th style="border:1px solid black; padding:8px;">項目</th>
<th style="border:1px solid black; padding:8px;">年柱</th>
</tr>
<tr><td style="border:1px solid black; padding:8px;">干支</td><td style="border:1px solid black; padding:8px;">{year_kanshi}</td></tr>
<tr><td style="border:1px solid black; padding:8px;">天干</td><td style="border:1px solid black; padding:8px;">{year_kan}</td></tr>
<tr><td style="border:1px solid black; padding:8px;">地支</td><td style="border:1px solid black; padding:8px;">{year_shi}</td></tr>
<tr><td style="border:1px solid black; padding:8px;">天通変</td><td style="border:1px solid black; padding:8px;">{ten_tsuhen}</td></tr>
<tr><td style="border:1px solid black; padding:8px;">地通変</td><td style="border:1px solid black; padding:8px;">{chi_tsuhen}</td></tr>
<tr><td style="border:1px solid black; padding:8px;">十二運</td><td style="border:1px solid black; padding:8px;">{juniun}</td></tr>
<tr><td style="border:1px solid black; padding:8px;">神殺・貴人</td><td style="border:1px solid black; padding:8px;">{shinsatsu_text}</td></tr>
</table>
""", unsafe_allow_html=True)


def show_kantei_memo_area(prefix):
    st.markdown("---")
    st.markdown("## 風林火山を見ながら書く鑑定メモ")

    st.markdown("### 通変星の解釈")
    tsuhen_memo = st.text_area(
        "林の巻を参照して、通変星の意味を書いてください",
        placeholder="基本性質、強く出る場面、注意点など",
        height=180,
        key=f"{prefix}_tsuhen_memo"
    )

    st.markdown("### 十二運の解釈")
    juniun_memo = st.text_area(
        "風の巻を参照して、十二運の意味を書いてください",
        placeholder="エネルギーの状態、成長段階、現れ方など",
        height=180,
        key=f"{prefix}_juniun_memo"
    )

    st.markdown("### 神殺・貴人の解釈")
    shinsatsu_memo = st.text_area(
        "林の巻を参照して、神殺・貴人の意味を書いてください",
        placeholder="意味、守護、注意点、現実での出方など",
        height=180,
        key=f"{prefix}_shinsatsu_memo"
    )

    st.markdown("### 総合解釈")
    total_memo = st.text_area(
        "通変星・十二運・神殺を重ねて、この方の宿命の起点をまとめてください",
        placeholder="この方が先祖から受け継いだ力、人生で活かすテーマ、現実での現れ方など",
        height=240,
        key=f"{prefix}_total_memo"
    )

    st.markdown("### 龍メモ")
    ryu_memo = st.text_area(
        "直感・霊感・浮かんだイメージを書いてください",
        placeholder="守護の感覚、浮かぶ情景、鑑定中に気になった言葉など",
        height=150,
        key=f"{prefix}_ryu_memo"
    )

    return tsuhen_memo, juniun_memo, shinsatsu_memo, total_memo, ryu_memo


def join_shinsatsu(auto_list, manual_text):
    items = []

    for item in auto_list:
        if item and item not in items:
            items.append(item)

    if manual_text:
        manual_items = manual_text.replace("，", ",").replace("、", ",").split(",")
        for item in manual_items:
            clean_item = item.strip()
            if clean_item and clean_item not in items:
                items.append(clean_item)

    return "、".join(items) if items else "該当なし"


# =========================
# 入力モード
# =========================
mode = st.radio("入力方法", ["かんたん入力", "プロ入力"])


# =========================
# かんたん入力
# =========================
if mode == "かんたん入力":
    st.markdown("## かんたん入力")

    name = st.text_input("お名前", key="easy_name")
    birth_text = st.text_input("生年月日（例：2000-01-01）", key="easy_birth_text")

    try:
        birth_date = datetime.strptime(birth_text, "%Y-%m-%d").date() if birth_text else None
    except ValueError:
        birth_date = None

    unknown_time = st.checkbox("出生時間が不明", key="easy_unknown_time")

    if not unknown_time:
        birth_time = st.time_input("出生時間", value=time(12, 0), key="easy_birth_time")
    else:
        birth_time = None

    gender = st.selectbox("性別", ["女性", "男性"], key="easy_gender")

    manual_shinsatsu = st.text_input(
        "神殺・貴人（手入力・任意）",
        placeholder="例：天乙貴人、華蓋、駅馬",
        key="easy_manual_shinsatsu"
    )

    if st.button("命式表を作成する", key="easy_submit"):
        if birth_date is None:
            st.error("生年月日は 2000-01-01 の形式で入力してください")
            st.stop()

        year_kanshi = get_year_kanshi(birth_date.year)
        year_kan = year_kanshi[0]
        year_shi = year_kanshi[1]

        day_kanshi = get_day_kanshi(birth_date)
        day_kan = day_kanshi[0]

        year_zokan = get_main_zokan(year_shi)

        ten_tsuhen = get_tsuhen(day_kan, year_kan)
        chi_tsuhen = get_tsuhen(day_kan, year_zokan)
        juniun = get_juniun_by_kan_shi(year_kan, year_shi)

        auto_shinsatsu = get_auto_shinsatsu(year_kan, year_shi)
        shinsatsu_text = join_shinsatsu(auto_shinsatsu, manual_shinsatsu)

        st.session_state["easy_result"] = {
            "name": name,
            "year_kan": year_kan,
            "year_shi": year_shi,
            "year_kanshi": year_kanshi,
            "ten_tsuhen": ten_tsuhen,
            "chi_tsuhen": chi_tsuhen,
            "juniun": juniun,
            "shinsatsu_text": shinsatsu_text,
        }

    if "easy_result" in st.session_state:
        result = st.session_state["easy_result"]

        show_meishiki_table(
            result["name"],
            result["year_kan"],
            result["year_shi"],
            result["ten_tsuhen"],
            result["chi_tsuhen"],
            result["juniun"],
            result["shinsatsu_text"]
        )

        st.markdown("---")
        st.markdown("## あなたの本質")
        st.write(get_simple_character_text(result["year_kan"], result["year_shi"]))

        tsuhen_memo, juniun_memo, shinsatsu_memo, total_memo, ryu_memo = show_kantei_memo_area("easy")

        if st.button("鑑定文をまとめる", key="easy_report_button"):
            report = make_final_report(
                result["name"],
                result["year_kanshi"],
                result["ten_tsuhen"],
                result["chi_tsuhen"],
                result["juniun"],
                result["shinsatsu_text"],
                tsuhen_memo,
                juniun_memo,
                shinsatsu_memo,
                total_memo,
                ryu_memo
            )

            st.markdown("---")
            st.markdown("## 鑑定メモまとめ")
            st.text_area("コピーして使えます", value=report, height=500, key="easy_final_report")


# =========================
# プロ入力
# =========================
else:
    st.markdown("## プロ入力")

    name = st.text_input("お名前", key="pro_name")

    col1, col2 = st.columns(2)
    with col1:
        year_kan = st.selectbox("年柱 天干", tenkan, key="pro_year_kan")
    with col2:
        year_shi = st.selectbox("年柱 地支", chishi, key="pro_year_shi")

    st.markdown("### 通変星・十二運")
    col3, col4, col5 = st.columns(3)
    with col3:
        ten_tsuhen = st.selectbox("天通変", tsuhen_list, key="pro_ten_tsuhen")
    with col4:
        chi_tsuhen = st.selectbox("地通変", tsuhen_list, key="pro_chi_tsuhen")
    with col5:
        juniun = st.selectbox("十二運", juniun_list, key="pro_juniun")

    st.markdown("### 神殺・貴人")
    manual_shinsatsu = st.text_area(
        "神殺・貴人（手入力）",
        placeholder="例：天乙貴人、太極貴人、華蓋、駅馬\nカンマ区切り・読点区切り・改行入力でもOK",
        height=120,
        key="pro_manual_shinsatsu"
    )

    if st.button("命式表を作成する", key="pro_submit"):
        year_kanshi = year_kan + year_shi

        # プロ入力では神殺は手入力を正とする
        shinsatsu_text = join_shinsatsu([], manual_shinsatsu.replace("\n", ","))

        st.session_state["pro_result"] = {
            "name": name,
            "year_kan": year_kan,
            "year_shi": year_shi,
            "year_kanshi": year_kanshi,
            "ten_tsuhen": ten_tsuhen,
            "chi_tsuhen": chi_tsuhen,
            "juniun": juniun,
            "shinsatsu_text": shinsatsu_text,
        }

    if "pro_result" in st.session_state:
        result = st.session_state["pro_result"]

        show_meishiki_table(
            result["name"],
            result["year_kan"],
            result["year_shi"],
            result["ten_tsuhen"],
            result["chi_tsuhen"],
            result["juniun"],
            result["shinsatsu_text"]
        )

        st.markdown("---")
        st.markdown("## あなたの本質")
        st.write(get_simple_character_text(result["year_kan"], result["year_shi"]))

        tsuhen_memo, juniun_memo, shinsatsu_memo, total_memo, ryu_memo = show_kantei_memo_area("pro")

        if st.button("鑑定文をまとめる", key="pro_report_button"):
            report = make_final_report(
                result["name"],
                result["year_kanshi"],
                result["ten_tsuhen"],
                result["chi_tsuhen"],
                result["juniun"],
                result["shinsatsu_text"],
                tsuhen_memo,
                juniun_memo,
                shinsatsu_memo,
                total_memo,
                ryu_memo
            )

            st.markdown("---")
            st.markdown("## 鑑定メモまとめ")
            st.text_area("コピーして使えます", value=report, height=500, key="pro_final_report")
