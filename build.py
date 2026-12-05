#!/usr/bin/env python3
"""Build drymaster.hk and drymaster.sg from one source.

    python3 build.py        -> writes site-hk/ and site-sg/

Edit data.py, assets/ or this file, never the generated site-*/ folders.
"""
import html, json, os, shutil
from data import MODELS, SPEC_ROWS, CONFIG, CONTROL, FEATURES

ROOT = os.path.dirname(os.path.abspath(__file__))
DIMS = json.load(open(os.path.join(ROOT, "assets/images/dims.json")))

SITES = {
    "hk": {
        "base": "https://www.drymaster.hk",
        "langs": ["en", "zh"],
        "tel": "+85221210968", "tel_show": "+852 2121 0968",
        "wa": "85284043880", "wa_show": "+852 8404 3880",
        "address": None,
        "energy_label": False,  # UTC22 Grade 1 not issued yet (see erv-sg note); flip to True once confirmed
        "plug": "UK-type 3-pin plug",
        "market": {"en": "Hong Kong", "zh": "香港"},
        "hreflang": {"en": "en-HK", "zh": "zh-HK"},
        "other": ("https://www.drymaster.sg", "Singapore: drymaster.sg"),
    },
    "sg": {
        "base": "https://www.drymaster.sg",
        "langs": ["en"],
        "tel": "+6567729962", "tel_show": "+65 6772 9962",
        "wa": "6589859886", "wa_show": "+65 8985 9886",
        "address": ("Block B, Cititech Industrial Building", "629 Aljunied Road, #07-08", "Singapore 389838"),
        "energy_label": False,
        "plug": "Type G plug",
        "market": {"en": "Singapore"},
        "hreflang": {"en": "en-SG"},
        "other": ("https://www.drymaster.hk", "Hong Kong: drymaster.hk"),
    },
}

e = html.escape


def img(name, alt, cls="", lazy=True, sizes=None, prefix="/images/"):
    w, h = DIMS[name]
    attrs = f'src="{prefix}{name}" alt="{e(alt)}" width="{w}" height="{h}"'
    if cls:
        attrs += f' class="{cls}"'
    attrs += ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f"<img {attrs}>"


ICON_CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.66 15l-1.3 4.3a.6.6 0 0 0 .75.75l4.3-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.15.9.9 0 0 0-.72-.09l-2.6.79.79-2.6a.9.9 0 0 0-.09-.72A8.2 8.2 0 1 1 12 20.2Z"/></svg>'
ICON_LOGO = '<svg viewBox="0 0 28 28" aria-hidden="true"><rect x="2" y="3" width="24" height="3" rx="1.5" fill="#15212a"/><path d="M14 9c-3.2 4-5.6 7.1-5.6 10.1a5.6 5.6 0 0 0 11.2 0C19.6 16.1 17.2 13 14 9Z" fill="#0d6b75"/></svg>'

# ---------------------------------------------------------------- copy
T = {
    "en": {
        "nav": [("#models", "Models"), ("#how", "How it works"), ("#sizing", "Sizing"), ("#faq", "FAQ"), ("#contact", "Contact")],
        "menu": "Menu",
        "skip": "Skip to content",
        "wa_btn": "WhatsApp us",
        "tagline": "Ceiling dehumidifiers that dry the whole home",
        "hero_eyebrow": "Ceiling dehumidifiers · {market}",
        "hero_h1": "Whole-home dehumidification, hidden in the ceiling",
        "hero_lead": "The DBA UTC series sits above your false ceiling and sends dry air through ducts to each room. Nothing stands on the floor, there is no tank to empty, and it keeps the humidity you set, day and night.",
        "hero_btn1": "See the four models",
        "hero_btn2": "Ask on WhatsApp",
        "hero_facts": ["22 to 120 litres a day", "From 37 dB(A) at 3 m", "WiFi app and RS485 Modbus"],
        "hero_alt": "A DBA UTC unit fitted inside a false ceiling, with slim grilles in the room below",
        "how_eyebrow": "How it works",
        "how_h2": "One unit above the ceiling, dry air in every room",
        "how_p": "A portable dehumidifier dries one room and fills a tank. A ceiling unit works on the whole flat from out of sight and drains itself.",
        "steps": [
            ("It hides in the false ceiling", "Only the slim supply and return grilles show in the room."),
            ("Damp air goes in, dry air comes out", "A return duct draws air into the unit. Supply ducts carry it, dried, back to each room."),
            ("It holds the level you set", "A humidity sensor and the wall panel keep the room anywhere from 20% to 95% RH."),
            ("The water drains away on its own", "A built-in pump lifts condensate up to 1.8 m to your drain."),
        ],
        "diagram_alt": "Cut-away of a flat with one ceiling unit and ducts running to each room",
        "install_h3": "What the installation looks like",
        "install_p": "The unit hangs above the false ceiling. A return duct brings room air in, a supply duct sends it back out, and the humidity sensor and wall panel sit in the room.",
        "install_alt": "Diagram of a ceiling installation with return duct, supply duct, drain outlet, sensor and wall panel",
        "ceiling_alt": "A DBA UTC unit inside an open false ceiling",
        "install_cap1": "Typical concealed-ceiling installation, with ducted return and supply air.",
        "install_cap2": "Concealed above the false ceiling. Only slim grilles remain in view.",
        "models_eyebrow": "The UTC series",
        "models_h2": "Four sizes, one design",
        "models_p": "Every model has the same controls, the same UV-C lamp and the same built-in drain pump. They differ in how much water they remove and how much floor area they cover.",
        "k_litres": "Water removed", "k_area": "Cover area", "k_noise": "Noise at 3 m",
        "per_day": "L/day", "sqft": "sq ft",
        "view": "View {m}",
        "sizing_eyebrow": "Sizing",
        "sizing_h2": "Which size do I need?",
        "sizing_p": "Start with the floor area you want to keep dry. The ratings below come from DBA's own specification sheets.",
        "th_area": "Floor area", "th_model": "Model", "th_water": "Water removed (30°C, 80% RH)", "th_best": "Good for",
        "sizing_note": "Somewhere between sizes, or more than one floor? Send us the floor plan on WhatsApp and we will suggest a setup.",
        "features_eyebrow": "Built in",
        "features_h2": "Every model comes with",
        "compare_eyebrow": "Compare",
        "compare_h2": "The four models side by side",
        "c_rows": [("dh_30", "Water removed (30°C 80%RH)"), ("dh_267", "Water removed (26.7°C 60%RH)"), ("area", "Cover area"), ("airflow", "Airflow"), ("noise", "Noise (at 3 m)"), ("power", "Rated power"), ("duct", "Duct size"), ("dims", "Dimensions (mm)"), ("weight", "Weight"), ("refrigerant", "Refrigerant")],
        "faq_eyebrow": "Questions",
        "faq_h2": "Common questions",
        "contact_eyebrow": "Contact",
        "contact_h2": "Tell us about the space",
        "contact_p": "Send the floor area and, if you have it, a floor plan. We will tell you which model fits and how the ducts would run.",
        "c_wa": "WhatsApp", "c_tel": "Phone", "c_addr": "Office",
        "f_title": "Start a WhatsApp message",
        "f_model": "Model", "f_unsure": "Not sure yet",
        "f_area": "Floor area (optional)", "f_area_ph": "e.g. 900 sq ft",
        "f_place": "Type of space (optional)", "f_place_ph": "e.g. 3-bedroom flat",
        "f_send": "Open WhatsApp",
        "f_hello": "Hi Drymaster, I'd like to ask about the UTC ceiling dehumidifiers.",
        "f_lmodel": "Model:", "f_lunsure": "Model: not sure yet", "f_larea": "Floor area:", "f_lplace": "Space:",
        "foot_models": "Models", "foot_contact": "Contact",
        "foot_line": "DBA UTC ultra-thin ceiling dehumidifiers for homes and offices in {market}.",
        "rights": "© <span id=\"yr\">2026</span> Drymaster · {market}",
        # product page
        "crumb_home": "Home", "crumb_models": "Models",
        "p_eyebrow": "Ultra-thin series",
        "p_sub": "Ceiling-concealed dehumidifier",
        "p_ask": "Ask about the {m}",
        "p_specs_btn": "Full specifications",
        "s_litres": "Water removed a day", "s_area": "Cover area", "s_noise": "Noise at 3 m", "s_airflow": "Airflow",
        "energy": "Hong Kong Grade 1 Energy Label",
        "energy_alt": "Grade 1 Energy Label",
        "p_features_h2": "What's built in",
        "p_whole_eyebrow": "Whole-home dehumidification",
        "p_whole_h2": "Concealed in the ceiling. Comfort in every room.",
        "p_whole_p": "Installed above the false ceiling with only a slim grille in view. Ducting carries dry air to every room, and the unit runs automatically day and night without taking up any floor space.",
        "p_whole_list": [("No floor space", "Fully concealed, the floor stays clear."), ("WiFi app and RS485", "App control and RS485 Modbus."), ("One unit, every room", "Ducted to each room that needs it.")],
        "p_install_h2": "Installation",
        "p_dims_h2": "Dimensions",
        "top": "Top view", "side": "Side view",
        "p_specs_h2": "Specifications",
        "param": "Parameter",
        "p_config_h3": "In the box", "p_control_h3": "Controls",
        "p_other_h2": "Other models in the series",
        "p_cta_h2": "Not sure the {m} is the right size?",
        "p_cta_p": "Send us the floor area or a floor plan and we will check it for you.",
    },
    "zh": {
        "nav": [("#models", "型號"), ("#how", "運作原理"), ("#sizing", "選購指南"), ("#faq", "常見問題"), ("#contact", "聯絡我們")],
        "menu": "選單",
        "skip": "跳至主要內容",
        "wa_btn": "WhatsApp 查詢",
        "tagline": "隱藏式天花抽濕機，全屋保持乾爽",
        "hero_eyebrow": "天花式抽濕機 · {market}",
        "hero_h1": "全屋抽濕，隱藏於天花之內",
        "hero_lead": "DBA UTC 超薄系列安裝於假天花內，經風管將乾爽空氣送到各個房間。不佔地面空間，毋須倒水，並按設定濕度全日自動運行。",
        "hero_btn1": "查看四款型號",
        "hero_btn2": "WhatsApp 查詢",
        "hero_facts": ["每日抽濕量 22 至 120 公升", "3 米處噪音低至 37 dB(A)", "支援 WiFi App 及 RS485 Modbus"],
        "hero_alt": "安裝於假天花內的 DBA UTC 主機，室內只見纖薄風口",
        "how_eyebrow": "運作原理",
        "how_h2": "一部主機藏於天花，每個房間同樣乾爽",
        "how_p": "座地抽濕機只能處理單一房間，水箱亦須定時清理。天花式抽濕機隱藏安裝，可同時照顧整個單位，並自動排水。",
        "steps": [
            ("主機隱藏於假天花內", "室內只見纖薄的送風及回風口。"),
            ("潮濕空氣進入，乾爽空氣送出", "回風管將室內空氣抽入主機，抽濕後經送風管送回各個房間。"),
            ("按設定濕度自動運行", "濕度感應器配合牆上控制屏，濕度可於 20% 至 95% RH 之間設定。"),
            ("冷凝水自動排走", "內置排水泵，揚程達 1.8 米，將冷凝水排至去水位。"),
        ],
        "diagram_alt": "住宅剖面示意圖：一部天花主機經風管接駁各個房間",
        "install_h3": "安裝示意",
        "install_p": "主機吊裝於假天花之上，回風管抽入室內空氣，送風管將乾爽空氣送出；濕度感應器及牆上控制屏則設於室內。",
        "install_alt": "天花安裝示意圖，標示回風管、送風管、排水口、溫濕度感應器及牆上控制屏",
        "ceiling_alt": "安裝於假天花內的 DBA UTC 主機",
        "install_cap1": "典型天花隱藏式安裝，配合回風及送風風管。",
        "install_cap2": "隱藏於假天花板內，外露僅為纖薄出風口。",
        "models_eyebrow": "UTC 超薄系列",
        "models_h2": "四款容量，同一設計",
        "models_p": "各型號均配備相同的控制功能、UV-C 殺菌燈及內置排水泵，分別在於每日抽濕量及適用面積。",
        "k_litres": "每日抽濕量", "k_area": "適用面積", "k_noise": "3 米處噪音",
        "per_day": "公升／日", "sqft": "平方呎",
        "view": "查看 {m}",
        "sizing_eyebrow": "選購指南",
        "sizing_h2": "應該選擇哪一款？",
        "sizing_p": "先以需要抽濕的面積作準。下表數據取自 DBA 官方規格表。",
        "th_area": "面積", "th_model": "型號", "th_water": "抽濕量（30°C、80% RH）", "th_best": "適用場所",
        "sizing_note": "面積介乎兩款之間，或需要照顧多於一層？歡迎透過 WhatsApp 傳送平面圖，我們會建議合適的配置。",
        "features_eyebrow": "標準配備",
        "features_h2": "每款型號均配備",
        "compare_eyebrow": "比較",
        "compare_h2": "四款型號規格比較",
        "c_rows": [("dh_30", "抽濕量 (30°C 80%RH)"), ("dh_267", "抽濕量 (26.7°C 60%RH)"), ("area", "適用面積"), ("airflow", "風量"), ("noise", "噪音（3 米處）"), ("power", "額定功率"), ("duct", "風管尺寸"), ("dims", "尺寸 (mm)"), ("weight", "重量"), ("refrigerant", "雪種")],
        "faq_eyebrow": "常見問題",
        "faq_h2": "常見問題",
        "contact_eyebrow": "聯絡我們",
        "contact_h2": "告訴我們您的空間",
        "contact_p": "請提供需要抽濕的面積，如有平面圖更佳。我們會建議合適型號及風管走向。",
        "c_wa": "WhatsApp", "c_tel": "電話", "c_addr": "辦事處",
        "f_title": "以 WhatsApp 查詢",
        "f_model": "型號", "f_unsure": "未決定",
        "f_area": "面積（選填）", "f_area_ph": "例如 900 平方呎",
        "f_place": "場所類型（選填）", "f_place_ph": "例如 三房單位",
        "f_send": "開啟 WhatsApp",
        "f_hello": "你好，我想查詢 UTC 天花式抽濕機。",
        "f_lmodel": "型號：", "f_lunsure": "型號：未決定", "f_larea": "面積：", "f_lplace": "場所：",
        "foot_models": "型號", "foot_contact": "聯絡",
        "foot_line": "DBA UTC 超薄天花式抽濕機，適用於{market}住宅及辦公室。",
        "rights": "© <span id=\"yr\">2026</span> Drymaster · {market}",
        "crumb_home": "主頁", "crumb_models": "型號",
        "p_eyebrow": "超薄系列",
        "p_sub": "天花式抽濕機",
        "p_ask": "查詢 {m}",
        "p_specs_btn": "詳細規格",
        "s_litres": "每日抽濕量", "s_area": "適用面積", "s_noise": "3 米處噪音", "s_airflow": "風量",
        "energy": "香港一級能源標籤",
        "energy_alt": "一級能源標籤",
        "p_features_h2": "主要功能",
        "p_whole_eyebrow": "全屋抽濕系統",
        "p_whole_h2": "天花隱藏安裝，全屋乾爽舒適",
        "p_whole_p": "主機安裝於假天花板內，外露僅為纖薄出風口。透過風管將乾爽空氣送到每個房間，全自動日夜運行，完全不佔用地面空間。",
        "p_whole_list": [("不佔地面空間", "隱藏式安裝於天花，不佔空間。"), ("WiFi App 及 RS485", "手機 App 操控，支援 Modbus。"), ("一機多區", "風管接駁至各所需房間。")],
        "p_install_h2": "安裝示意圖",
        "p_dims_h2": "尺寸",
        "top": "俯視圖", "side": "側視圖",
        "p_specs_h2": "技術規格",
        "param": "參數",
        "p_config_h3": "配置", "p_control_h3": "控制",
        "p_other_h2": "同系列其他型號",
        "p_cta_h2": "不肯定 {m} 是否合適？",
        "p_cta_p": "請提供面積或平面圖，我們會為您核實。",
    },
}


def faq(lang, site):
    m = {x["short"]: x for x in MODELS}
    plug_en = site["plug"]
    if lang == "zh":
        return [
            ("天花式抽濕機與座地抽濕機有何分別？",
             "座地抽濕機只能處理所在的房間，水箱亦須定時清理。UTC 系列安裝於假天花內，經風管同時為多個房間抽濕，冷凝水由內置水泵自動排走，不佔地面空間。"),
            ("冷凝水如何排走？",
             "每款型號均內置排水泵，揚程達 1.8 米，排水口規格為 DN15。如排水受阻，浮球感應器偵測水滿即自動停機。"),
            ("運行時有多大聲？",
             f"於 3 米處量度，UTC22 為 {m['UTC22']['noise']} dB(A)，UTC55 為 {m['UTC55']['noise']} dB(A)，UTC68 為 {m['UTC68']['noise']} dB(A)，UTC120 為 {m['UTC120']['noise']} dB(A)。機身側板設有隔音棉，並採用多重防震設計。"),
            ("假天花需要預留多少空間？",
             f"機身高度分別為：UTC22 {m['UTC22']['height_mm']} mm、UTC55 {m['UTC55']['height_mm']} mm、UTC68 {m['UTC68']['height_mm']} mm、UTC120 {m['UTC120']['height_mm']} mm。實際所需空間另須計及風管及檢修位置，安裝前請與我們或您的承辦商確認。"),
            ("可以用手機或智能家居控制嗎？",
             "可以。每部機均配備 86×86mm LCD 牆上控制屏及遙控器，亦支援 WiFi App。如需接駁 BMS 或智能家居系統，可使用 RS485 (Modbus) 或乾接點輸入。"),
            ("可以設定哪些功能？",
             "濕度可於 20% 至 95% 之間設定，風速分高低兩檔，並設通風／抽濕模式切換、24 小時定時開關機、自動故障偵測及斷電記憶功能。"),
            ("使用甚麼電源及雪種？",
             "電源為 220–240V ~50Hz，附英式三腳插頭及 5 米電線。雪種方面，UTC22 使用 R290，UTC55 使用 R32，UTC68 及 UTC120 使用 R410A。"),
        ]
    return [
        ("How is this different from a portable dehumidifier?",
         "A portable unit dries the room it stands in, and someone has to empty the tank. A UTC unit sits in the false ceiling, dries several rooms at once through ducts, and pumps its own water away. Nothing takes up floor space."),
        ("Where does the water go?",
         "Every model has a built-in drain pump that lifts condensate up to 1.8 m into a DN15 drain. If the water backs up, a float sensor stops the unit."),
        ("How loud is it?",
         f"Measured 3 m away, the UTC22 runs at {m['UTC22']['noise']} dB(A), the UTC55 at {m['UTC55']['noise']} dB(A), the UTC68 at {m['UTC68']['noise']} dB(A) and the UTC120 at {m['UTC120']['noise']} dB(A). The side panels are lined with acoustic insulation and the unit sits on shock-absorbing mounts."),
        ("How much ceiling space do I need?",
         f"The unit bodies are {m['UTC22']['height_mm']} mm tall for the UTC22, {m['UTC55']['height_mm']} mm for the UTC55, {m['UTC68']['height_mm']} mm for the UTC68 and {m['UTC120']['height_mm']} mm for the UTC120. You also need room for the ducts and for service access, so check the space with us or your contractor before you build."),
        ("Can I control it from my phone or a smart-home system?",
         "Yes. Each unit comes with an 86 × 86 mm LCD wall panel and a remote, and it works with a WiFi app. For a BMS or smart-home system there is RS485 (Modbus) and a dry contact input."),
        ("What can I set?",
         "Humidity anywhere from 20% to 95%, fan speed low or high, ventilation or dehumidification mode, and a 24-hour on/off timer. It remembers its settings after a power cut and checks itself for faults."),
        ("What power supply and refrigerant does it use?",
         f"All models run on 220–240V ~50Hz and come with a {plug_en} on a 5 m cable. The UTC22 uses R290, the UTC55 uses R32, and the UTC68 and UTC120 use R410A."),
    ]


# ---------------------------------------------------------------- layout
def path_for(lang, page):
    """page: '' for home, or a model slug."""
    pre = "/zh" if lang == "zh" else ""
    if page:
        return f"{pre}/products/{page}/"
    return f"{pre}/" if pre else "/"


def head(site_key, lang, page, title, desc, og_img="/images/og.jpg", jsonld=None):
    s = SITES[site_key]
    url = s["base"] + path_for(lang, page)
    alts = []
    for k, ss in SITES.items():
        for l in ss["langs"]:
            alts.append(f'<link rel="alternate" hreflang="{ss["hreflang"][l]}" href="{ss["base"]}{path_for(l, page)}">')
    alts.append(f'<link rel="alternate" hreflang="x-default" href="{SITES["hk"]["base"]}{path_for("en", page)}">')
    ld = ""
    for block in (jsonld or []):
        ld += f'\n<script type="application/ld+json">{json.dumps(block, ensure_ascii=False)}</script>'
    return f"""<!DOCTYPE html>
<html lang="{s['hreflang'][lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{chr(10).join(alts)}
<meta property="og:type" content="{'product' if page else 'website'}">
<meta property="og:site_name" content="Drymaster">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{s['base']}{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
<script src="/script.js" defer></script>{ld}
</head>
<body>"""


def header(site_key, lang, page):
    s = SITES[site_key]
    t = T[lang]
    home = path_for(lang, "")
    links = "".join(f'<a href="{home}{h}">{e(lbl)}</a>' for h, lbl in t["nav"])
    lang_link = ""
    if len(s["langs"]) > 1:
        other = "en" if lang == "zh" else "zh"
        lbl = "English" if other == "en" else "中文"
        lang_link = f'<a class="lang" href="{path_for(other, page)}" hreflang="{s["hreflang"][other]}" lang="{s["hreflang"][other]}">{lbl}</a>'
    return f"""<a class="skip" href="#main">{t['skip']}</a>
<header class="site-head">
<div class="wrap head-in">
<a class="brand" href="{home}" aria-label="Drymaster home">{ICON_LOGO}Drymaster</a>
<nav class="nav" id="nav" aria-label="Main">{links}</nav>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{t['menu']}</button>
<div class="head-cta">{lang_link}<a class="btn btn-wa" href="https://wa.me/{s['wa']}" target="_blank" rel="noopener">{ICON_CHAT}{t['wa_btn']}</a></div>
</div>
</header>
<main id="main">"""


def footer(site_key, lang):
    s = SITES[site_key]
    t = T[lang]
    mk = s["market"][lang]
    models = "".join(f'<li><a href="{path_for(lang, m["slug"])}">{m["model"]}</a></li>' for m in MODELS)
    addr = ""
    if s["address"]:
        addr = "<li>" + "<br>".join(e(x) for x in s["address"]) + "</li>"
    other_url, other_lbl = s["other"]
    return f"""</main>
<footer class="site-foot">
<div class="wrap">
<div class="foot-grid">
<div><p class="foot-brand">Drymaster</p><p>{e(t['foot_line'].format(market=mk))}</p><p><a href="{other_url}/">{e(other_lbl)}</a></p></div>
<div><h2>{t['foot_models']}</h2><ul>{models}</ul></div>
<div><h2>{t['foot_contact']}</h2><ul>
<li><a href="https://wa.me/{s['wa']}" target="_blank" rel="noopener">WhatsApp {s['wa_show']}</a></li>
<li><a href="tel:{s['tel']}">{s['tel_show']}</a></li>{addr}
</ul></div>
</div>
<div class="foot-bottom"><span>{t['rights'].format(market=e(mk))}</span></div>
</div>
</footer>
<a class="wa-float" href="https://wa.me/{s['wa']}" target="_blank" rel="noopener" aria-label="{e(t['wa_btn'])}">{ICON_CHAT}</a>
</body>
</html>
"""


def model_card(lang, m, heading="h3"):
    t = T[lang]
    return f"""<a class="card" href="{path_for(lang, m['slug'])}">
<div class="card-img">{img(m['img'], m['model'])}</div>
<div class="card-body">
<{heading}>{m['model']}</{heading}>
<p class="for">{e(m['for'][lang])}</p>
<dl class="kv"><dt>{t['k_litres']}</dt><dd>{m['litres']} {t['per_day']}</dd><dt>{t['k_area']}</dt><dd>{m['area']} {t['sqft']}</dd><dt>{t['k_noise']}</dt><dd>{m['noise']} dB(A)</dd></dl>
<span class="more">{e(t['view'].format(m=m['short']))} →</span>
</div></a>"""


def contact_section(site_key, lang, preselect=""):
    s = SITES[site_key]
    t = T[lang]
    opts = f'<option value="">{t["f_unsure"]}</option>' + "".join(
        f'<option{" selected" if m["model"] == preselect else ""}>{m["model"]}</option>' for m in MODELS)
    addr = ""
    if s["address"]:
        addr = f'<li><span>{t["c_addr"]}</span><b>{"<br>".join(e(x) for x in s["address"])}</b></li>'
    return f"""<section id="contact" class="sec-soft">
<div class="wrap contact">
<div>
<p class="eyebrow">{t['contact_eyebrow']}</p>
<h2>{t['contact_h2']}</h2>
<p class="lead">{t['contact_p']}</p>
<ul class="contact-list mt-28">
<li><span>{t['c_wa']}</span><a href="https://wa.me/{s['wa']}" target="_blank" rel="noopener">{s['wa_show']}</a></li>
<li><span>{t['c_tel']}</span><a href="tel:{s['tel']}">{s['tel_show']}</a></li>{addr}
</ul>
</div>
<div class="contact-box">
<h3>{t['f_title']}</h3>
<form id="wa-form" class="wa-form" data-wa="{s['wa']}" data-hello="{e(t['f_hello'])}" data-l-model="{e(t['f_lmodel'])}" data-l-unsure="{e(t['f_lunsure'])}" data-l-area="{e(t['f_larea'])}" data-l-place="{e(t['f_lplace'])}">
<label for="f-model">{t['f_model']}</label>
<select id="f-model" name="model">{opts}</select>
<label for="f-area">{t['f_area']}</label>
<input id="f-area" name="area" type="text" inputmode="text" autocomplete="off" placeholder="{e(t['f_area_ph'])}">
<label for="f-place">{t['f_place']}</label>
<input id="f-place" name="place" type="text" autocomplete="off" placeholder="{e(t['f_place_ph'])}">
<button class="btn btn-wa" type="submit">{ICON_CHAT}{t['f_send']}</button>
</form>
</div>
</div>
</section>"""


def features_grid(lang, heading="h3"):
    out = []
    for f in FEATURES:
        title, body = f[lang]
        out.append(f'<div class="feature">{img(f["img"], title)}<div><{heading}>{e(title)}</{heading}><p>{e(body)}</p></div></div>')
    return '<div class="features">' + "".join(out) + "</div>"


# ---------------------------------------------------------------- pages
def home(site_key, lang):
    s = SITES[site_key]
    t = T[lang]
    mk = s["market"][lang]
    labeled = "utc22-install-labeled-cn.webp" if lang == "zh" else "utc22-install-labeled.webp"

    if lang == "zh":
        title = f"全屋天花式抽濕機｜DBA UTC 超薄系列｜Drymaster {mk}"
        desc = "DBA UTC 超薄天花式抽濕機，隱藏安裝於假天花內，經風管為全屋各房間抽濕。四款型號，每日抽濕量 22 至 120 公升，設 UV-C 殺菌燈及內置排水泵。"
    else:
        title = f"Whole-Home Ceiling Dehumidifiers in {mk} | Drymaster"
        desc = f"DBA UTC ultra-thin ceiling dehumidifiers hide above the false ceiling and dry every room through ducts. Four models, 22 to 120 L/day, in {mk}."

    steps = "".join(f"<li><strong>{e(a)}</strong><span>{e(b)}</span></li>" for a, b in t["steps"])
    cards = "".join(model_card(lang, m) for m in MODELS)

    rows = []
    for m in MODELS:
        rows.append(f'<tr><td>{m["area"]} {t["sqft"]}</td><td><a href="{path_for(lang, m["slug"])}">{m["model"]}</a></td><td>{m["litres"]} {t["per_day"]}</td><td>{e(m["for"][lang])}</td></tr>')
    sizing = "".join(rows)

    chead = "".join(f'<th scope="col"><a href="{path_for(lang, m["slug"])}">{m["short"]}</a></th>' for m in MODELS)
    crows = "".join(
        f'<tr><th scope="row">{e(lbl)}</th>' + "".join(f"<td>{e(m['specs'][k])}</td>" for m in MODELS) + "</tr>"
        for k, lbl in t["c_rows"])

    faqs = faq(lang, s)
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)

    org = {"@context": "https://schema.org", "@type": "Organization", "name": "Drymaster",
           "url": s["base"] + "/", "logo": s["base"] + "/favicon.svg",
           "contactPoint": {"@type": "ContactPoint", "telephone": s["tel"], "contactType": "sales",
                             "areaServed": "HK" if site_key == "hk" else "SG"}}
    if s["address"]:
        org["address"] = {"@type": "PostalAddress", "streetAddress": ", ".join(s["address"][:2]),
                          "addressLocality": "Singapore", "postalCode": "389838", "addressCountry": "SG"}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

    body = f"""
<section class="hero">
<div class="wrap hero-grid">
<div>
<p class="eyebrow">{e(t['hero_eyebrow'].format(market=mk))}</p>
<h1>{e(t['hero_h1'])}</h1>
<p class="lead">{e(t['hero_lead'])}</p>
<div class="btn-row"><a class="btn btn-primary" href="#models">{t['hero_btn1']}</a><a class="btn btn-ghost" href="https://wa.me/{s['wa']}" target="_blank" rel="noopener">{t['hero_btn2']}</a></div>
<ul class="hero-facts">{''.join(f'<li>{e(x)}</li>' for x in t['hero_facts'])}</ul>
</div>
<div class="hero-img">{img('utc22-install-ceiling.webp', t['hero_alt'], lazy=False)}</div>
</div>
</section>

<section id="how" class="sec-soft">
<div class="wrap">
<div class="split">
<div>
<p class="eyebrow">{t['how_eyebrow']}</p>
<h2>{e(t['how_h2'])}</h2>
<p class="lead">{e(t['how_p'])}</p>
<ol class="steps">{steps}</ol>
</div>
<div>{img('utc22-whole-home.webp', t['diagram_alt'])}</div>
</div>
<div class="split rev mt-72">
<div>
<h3 class="h3-lg">{e(t['install_h3'])}</h3>
<p class="lead">{e(t['install_p'])}</p>
</div>
<figure class="fig">{img(labeled, t['install_alt'])}<figcaption class="small muted mt-10">{e(t['install_cap1'])}</figcaption></figure>
</div>
</div>
</section>

<section id="models">
<div class="wrap">
<div class="sec-head"><p class="eyebrow">{t['models_eyebrow']}</p><h2>{e(t['models_h2'])}</h2><p>{e(t['models_p'])}</p></div>
<div class="models">{cards}</div>
</div>
</section>

<section id="sizing" class="sec-soft">
<div class="wrap">
<div class="sec-head"><p class="eyebrow">{t['sizing_eyebrow']}</p><h2>{e(t['sizing_h2'])}</h2><p>{e(t['sizing_p'])}</p></div>
<div class="table-scroll"><table class="size-table sizing">
<thead><tr><th scope="col">{t['th_area']}</th><th scope="col">{t['th_model']}</th><th scope="col">{t['th_water']}</th><th scope="col">{t['th_best']}</th></tr></thead>
<tbody>{sizing}</tbody></table></div>
<p class="note">{e(t['sizing_note'])}</p>
</div>
</section>

<section id="features">
<div class="wrap">
<div class="sec-head"><p class="eyebrow">{t['features_eyebrow']}</p><h2>{e(t['features_h2'])}</h2></div>
{features_grid(lang)}
</div>
</section>

<section id="compare" class="sec-soft">
<div class="wrap">
<div class="sec-head"><p class="eyebrow">{t['compare_eyebrow']}</p><h2>{e(t['compare_h2'])}</h2></div>
<div class="table-scroll"><table class="size-table compare">
<thead><tr><td></td>{chead}</tr></thead>
<tbody>{crows}</tbody></table></div>
</div>
</section>

<section id="faq">
<div class="wrap">
<div class="sec-head"><p class="eyebrow">{t['faq_eyebrow']}</p><h2>{e(t['faq_h2'])}</h2></div>
<div class="faq">{faq_html}</div>
</div>
</section>

{contact_section(site_key, lang)}
"""
    return head(site_key, lang, "", title, desc, jsonld=[org, faq_ld]) + header(site_key, lang, "") + body + footer(site_key, lang)


def product(site_key, lang, m):
    s = SITES[site_key]
    t = T[lang]
    mk = s["market"][lang]
    labeled = "utc22-install-labeled-cn.webp" if lang == "zh" else "utc22-install-labeled.webp"

    if lang == "zh":
        title = f"{m['model']} 天花式抽濕機｜每日 {m['litres']} 公升｜Drymaster {mk}"
        desc = f"{m['model']} 超薄天花式抽濕機，每日抽濕量 {m['litres']} 公升，適用面積 {m['area']} 平方呎，3 米處噪音 {m['noise']} dB(A)。設 UV-C 殺菌燈、內置排水泵及 WiFi App。"
    else:
        title = f"{m['model']} Ceiling Dehumidifier, {m['litres']} L/day | Drymaster"
        desc = f"{m['model']} ultra-thin ceiling dehumidifier: {m['litres']} L/day, covers {m['area']} sq ft, {m['noise']} dB(A) at 3 m. UV-C lamp, drain pump, WiFi app. See specs."

    sp = m["specs"]
    energy = ""
    if s["energy_label"] and m["energy_label_hk"]:
        energy = f'<div class="energy">{img("dba-grade-1-energy-label.webp", t["energy_alt"])}<span>{t["energy"]}</span></div>'

    whole_list = "".join(f"<li><strong>{e(a)}</strong> {e(b)}</li>" for a, b in t["p_whole_list"])
    spec_rows = "".join(f'<tr><th scope="row">{e(en if lang == "en" else zh)}</th><td>{e(sp[k])}</td></tr>' for k, en, zh in SPEC_ROWS)
    cfg = [x.replace("{plug}", s["plug"][0].upper() + s["plug"][1:]) for x in CONFIG[lang]]
    cfg_html = "".join(f"<li>{e(x)}</li>" for x in cfg)
    ctl_html = "".join(f"<li>{e(x)}</li>" for x in CONTROL[lang])
    others = "".join(model_card(lang, o) for o in MODELS if o is not m)
    short = m["short"].lower()

    prod_ld = {"@context": "https://schema.org", "@type": "Product", "name": m["model"], "model": m["model"],
               "brand": {"@type": "Brand", "name": "DBA"}, "category": "Ceiling dehumidifier",
               "image": s["base"] + "/images/" + m["img"], "description": desc,
               "url": s["base"] + path_for(lang, m["slug"])}
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": s["base"] + path_for(lang, "")},
        {"@type": "ListItem", "position": 2, "name": t["crumb_models"], "item": s["base"] + path_for(lang, "") + "#models"},
        {"@type": "ListItem", "position": 3, "name": m["model"], "item": s["base"] + path_for(lang, m["slug"])}]}

    body = f"""
<div class="wrap crumbs"><nav aria-label="Breadcrumb"><ol><li><a href="{path_for(lang, '')}">{t['crumb_home']}</a></li><li><a href="{path_for(lang, '')}#models">{t['crumb_models']}</a></li><li aria-current="page">{m['model']}</li></ol></nav></div>

<section class="p-hero">
<div class="wrap p-grid">
<div class="p-img">{img(m['img'], m['model'], lazy=False)}</div>
<div>
<p class="eyebrow">{t['p_eyebrow']}</p>
<h1>{m['model']}</h1>
<p class="p-sub">{t['p_sub']}</p>
<p class="lead">{e(m['intro'][lang])}</p>
<div class="stats">
<div class="stat"><b>{m['litres']}<small>L/day</small></b><span>{t['s_litres']}</span></div>
<div class="stat"><b>{m['area']}<small>sq ft</small></b><span>{t['s_area']}</span></div>
<div class="stat"><b>{m['noise']}<small>dB(A)</small></b><span>{t['s_noise']}</span></div>
<div class="stat"><b>{m['airflow']}<small>CMH</small></b><span>{t['s_airflow']}</span></div>
</div>
{energy}
<div class="btn-row"><a class="btn btn-wa" href="https://wa.me/{s['wa']}?text={e(t['f_hello'] + ' ' + t['f_lmodel'] + ' ' + m['model'])}" target="_blank" rel="noopener">{ICON_CHAT}{e(t['p_ask'].format(m=m['short']))}</a><a class="btn btn-ghost" href="#specs">{t['p_specs_btn']}</a></div>
</div>
</div>
</section>

<section class="sec-soft">
<div class="wrap">
<div class="sec-head"><h2>{t['p_features_h2']}</h2></div>
{features_grid(lang)}
</div>
</section>

<section>
<div class="wrap split">
<div>
<p class="eyebrow">{t['p_whole_eyebrow']}</p>
<h2>{e(t['p_whole_h2'])}</h2>
<p class="lead">{e(t['p_whole_p'])}</p>
<ul class="ticks mt-20">{whole_list}</ul>
</div>
<div>{img('utc22-whole-home.webp', t['diagram_alt'])}</div>
</div>
</section>

<section class="sec-soft">
<div class="wrap">
<div class="sec-head"><h2>{t['p_install_h2']}</h2></div>
<div class="shots">
<figure>{img(labeled, t['install_alt'])}<figcaption>{e(t['install_cap1'])}</figcaption></figure>
<figure>{img('utc22-install-ceiling.webp', t['ceiling_alt'])}<figcaption>{e(t['install_cap2'])}</figcaption></figure>
</div>
</div>
</section>

<section>
<div class="wrap">
<div class="sec-head"><h2>{t['p_dims_h2']}</h2><p>{e(sp['dims'])}</p></div>
<div class="dims">
<figure><div>{img(short + '-dim-top.webp', t['top'])}</div><figcaption>{t['top']}</figcaption></figure>
<figure><div>{img(short + '-dim-ends.webp', m['ends_label'][lang])}</div><figcaption>{e(m['ends_label'][lang])}</figcaption></figure>
<figure><div>{img(short + '-dim-side.webp', t['side'])}</div><figcaption>{t['side']}</figcaption></figure>
</div>
</div>
</section>

<section id="specs" class="sec-soft">
<div class="wrap">
<div class="sec-head"><h2>{t['p_specs_h2']}</h2></div>
<div class="table-scroll"><table class="spec-table">
<thead class="sr-only"><tr><th scope="col">{t['param']}</th><th scope="col">{m['model']}</th></tr></thead>
<tbody>{spec_rows}</tbody></table></div>
<div class="lists">
<div><h3>{t['p_config_h3']}</h3><ul class="ticks">{cfg_html}</ul></div>
<div><h3>{t['p_control_h3']}</h3><ul class="ticks">{ctl_html}</ul></div>
</div>
</div>
</section>

<section>
<div class="wrap">
<div class="sec-head"><h2>{t['p_other_h2']}</h2></div>
<div class="other">{others}</div>
</div>
</section>

{contact_section(site_key, lang, preselect=m['model'])}
"""
    return head(site_key, lang, m["slug"], title, desc, og_img="/images/" + m["img"].replace(".webp", ".jpg"),
                jsonld=[prod_ld, crumbs_ld]) + header(site_key, lang, m["slug"]) + body + footer(site_key, lang)


def not_found(site_key):
    s = SITES[site_key]
    t = T["en"]
    body = f"""
<section class="nf"><div class="wrap">
<h1>Page not found</h1>
<p class="lead mx-auto">That page has moved or never existed. The four UTC models are all on the home page.</p>
<div class="btn-row"><a class="btn btn-primary" href="/#models">See the models</a><a class="btn btn-ghost" href="https://wa.me/{s['wa']}" target="_blank" rel="noopener">WhatsApp us</a></div>
</div></section>"""
    h = head(site_key, "en", "", "Page not found | Drymaster", "This page could not be found. See the DBA UTC ceiling dehumidifier range on the Drymaster home page instead.")
    h = h.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
    return h + header(site_key, "en", "") + body + footer(site_key, "en")


# ---------------------------------------------------------------- write
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def build(site_key):
    s = SITES[site_key]
    out = os.path.join(ROOT, f"site-{site_key}")
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    for f in ("style.css", "script.js", "favicon.svg"):
        shutil.copy(os.path.join(ROOT, "assets", f), out)
    shutil.copytree(os.path.join(ROOT, "assets/images"), os.path.join(out, "images"),
                    ignore=shutil.ignore_patterns("dims.json"))
    if site_key == "sg":
        os.remove(os.path.join(out, "images/dba-grade-1-energy-label.webp"))
        os.remove(os.path.join(out, "images/utc22-install-labeled-cn.webp"))
    urls = []
    for lang in s["langs"]:
        pre = os.path.join(out, "zh") if lang == "zh" else out
        write(os.path.join(pre, "index.html"), home(site_key, lang))
        urls.append(s["base"] + path_for(lang, ""))
        for m in MODELS:
            write(os.path.join(pre, "products", m["slug"], "index.html"), product(site_key, lang, m))
            urls.append(s["base"] + path_for(lang, m["slug"]))
    write(os.path.join(out, "404.html"), not_found(site_key))
    write(os.path.join(out, "robots.txt"), f"User-agent: *\nAllow: /\n\nSitemap: {s['base']}/sitemap.xml\n")
    sm = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    write(os.path.join(out, "sitemap.xml"),
          f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    print(f"{site_key}: {len(urls)} pages -> {out}")


if __name__ == "__main__":
    for k in SITES:
        build(k)
