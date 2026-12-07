# Product facts for the Drymaster sites.
# Every figure comes from the DBA UTC product pages in ~/Downloads
# (DBA-UTC22/55/68/120_product_page*.html, Nov 2026 versions).
# UTC20 is discontinued (replaced by UTC22) and is left out on purpose.

MODELS = [
    {
        "slug": "dba-utc22",
        "model": "DBA-UTC22",
        "short": "UTC22",
        "img": "utc22-product.webp",
        "ends_label": {"en": "Inlet ⌀146 mm · Outlet ⌀146 mm", "zh": "入風口 ⌀146 mm · 出風口 ⌀146 mm"},
        "litres": 22, "area": "200–400", "noise": 37, "airflow": 220,
        "energy_label_hk": True,
        "for": {
            "en": "Apartments, bedrooms and small offices.",
            "zh": "住宅單位、睡房及小型辦公室。",
        },
        "intro": {
            "en": "The smallest unit in the series. It sits above the false ceiling, dries several rooms at once through short duct runs, and runs on its own day and night. A good fit for apartments, bedrooms and small offices.",
            "zh": "系列中最細小的型號。主機隱藏於假天花內，經風管同時為多個房間抽濕，全自動日夜運行，適合住宅單位、睡房及小型辦公室。",
        },
        "specs": {
            "dh_30": "22 L/Day", "dh_267": "11 L/Day", "area": "200–400 sqft",
            "airflow": "220 CMH", "noise": "37 dB(A)", "static": "80 Pa",
            "power": "198 W", "power_max": "330 W", "current": "0.9 A", "current_max": "1.55 A",
            "voltage": "220–240V ~50Hz", "lift": "1.4 m", "duct": "⌀146 mm", "drain": "DN15",
            "refrigerant": "R290 / 0.1 kg", "temp": "5–40°C", "weight": "27 kg",
            "dims": "865 × 376 × 201 mm",
        },
        "height_mm": 201,
    },
    {
        "slug": "dba-utc55",
        "model": "DBA-UTC55",
        "short": "UTC55",
        "img": "utc55-product.webp",
        "ends_label": {"en": "Inlet ⌀146 mm · Outlet ⌀146 mm", "zh": "入風口 ⌀146 mm · 出風口 ⌀146 mm"},
        "litres": 55, "area": "800–1000", "noise": 46, "airflow": 600,
        "energy_label_hk": False,
        "for": {
            "en": "Mid-size homes, villas and small commercial floors.",
            "zh": "中型住宅、別墅及小型商業樓層。",
        },
        "intro": {
            "en": "A mid-size unit with the highest airflow below the flagship. It handles a whole flat or a small commercial floor from one concealed position, with ducts running to each room.",
            "zh": "中型機種，風量僅次於旗艦型號。一部主機隱藏於天花，經風管接駁各房間，可照顧整個住宅單位或小型商業樓層。",
        },
        "specs": {
            "dh_30": "55 L/Day", "dh_267": "30 L/Day", "area": "800–1000 sqft",
            "airflow": "600 CMH", "noise": "46 dB(A)", "static": "100 Pa",
            "power": "700 W", "power_max": "930 W", "current": "3.2 A", "current_max": "4.3 A",
            "voltage": "220–240V ~50Hz", "lift": "1.4 m", "duct": "⌀146 mm", "drain": "DN15",
            "refrigerant": "R32 / 0.3 kg", "temp": "5–40°C", "weight": "38 kg",
            "dims": "970 × 436 × 238 mm",
        },
        "height_mm": 238,
    },
    {
        "slug": "dba-utc68",
        "model": "DBA-UTC68",
        "short": "UTC68",
        "img": "utc68-product.webp",
        "ends_label": {"en": "Inlet ⌀146 mm · Outlet ⌀146 mm", "zh": "入風口 ⌀146 mm · 出風口 ⌀146 mm"},
        "litres": 68, "area": "800–1000", "noise": 48, "airflow": 500,
        "energy_label_hk": False,
        "for": {
            "en": "Larger homes, villas and commercial floors.",
            "zh": "大型住宅、別墅及商業樓層。",
        },
        "intro": {
            "en": "Covers the same floor area as the UTC55 but removes more water each day. Pick it when the space is especially damp.",
            "zh": "適用面積與 UTC55 相同，但每日抽濕量更高，適合濕氣特別重的空間。",
        },
        "specs": {
            "dh_30": "68 L/Day", "dh_267": "42 L/Day", "area": "800–1000 sqft",
            "airflow": "500 CMH", "noise": "48 dB(A)", "static": "100 Pa",
            "power": "880 W", "power_max": "1250 W", "current": "4.0 A", "current_max": "5.7 A",
            "voltage": "220–240V ~50Hz", "lift": "1.4 m", "duct": "⌀146 mm", "drain": "DN15",
            "refrigerant": "R410A / 0.6 kg", "temp": "5–40°C", "weight": "42 kg",
            "dims": "1010 × 500 × 240 mm",
        },
        "height_mm": 240,
    },
    {
        "slug": "dba-utc120",
        "model": "DBA-UTC120",
        "short": "UTC120",
        "img": "utc120-product.webp",
        "ends_label": {"en": "Outlet ⌀196 mm · Inlet ⌀196 mm × 2", "zh": "出風口 ⌀196 mm · 入風口 ⌀196 mm × 2"},
        "litres": 120, "area": "1300–1500", "noise": 50, "airflow": 890,
        "energy_label_hk": False,
        "for": {
            "en": "Large villas, clubhouses and commercial spaces.",
            "zh": "大型別墅、會所及商業空間。",
        },
        "intro": {
            "en": "The flagship of the series. Two return inlets and larger ⌀196 mm ducts let one unit serve a large villa, a clubhouse or an open commercial space.",
            "zh": "系列旗艦型號。設兩個回風口及 ⌀196 mm 大口徑風管，一部主機即可照顧大型別墅、會所或開放式商業空間。",
        },
        "specs": {
            "dh_30": "120 L/Day", "dh_267": "53 L/Day", "area": "1300–1500 sqft",
            "airflow": "890 CMH", "noise": "50 dB(A)", "static": "100 Pa",
            "power": "1010 W", "power_max": "1600 W", "current": "4.7 A", "current_max": "7.4 A",
            "voltage": "220–240V ~50Hz", "lift": "1.4 m", "duct": "⌀196 mm", "drain": "DN15",
            "refrigerant": "R410A / 0.9 kg", "temp": "5–40°C", "weight": "64 kg",
            "dims": "1075 × 746 × 310 mm",
        },
        "height_mm": 310,
    },
]

SPEC_ROWS = [
    ("dh_30", "Dehumidification (30°C 80%RH)", "抽濕量 (30°C 80%RH)"),
    ("dh_267", "Dehumidification (26.7°C 60%RH)", "抽濕量 (26.7°C 60%RH)"),
    ("area", "Cover area", "適用面積"),
    ("airflow", "Airflow", "風量"),
    ("noise", "Noise level (at 3 m)", "噪音（3 米處聲壓級）"),
    ("static", "Static pressure", "靜壓"),
    ("power", "Rated power", "額定功率"),
    ("power_max", "Max. power", "最大功率"),
    ("current", "Rated current", "額定電流"),
    ("current_max", "Max. current", "最大電流"),
    ("voltage", "Voltage", "電壓"),
    ("lift", "Drain pump lift", "水泵揚程"),
    ("duct", "Air outlet / inlet size", "出風口／入風口尺寸"),
    ("drain", "Drain outlet size", "排水口規格"),
    ("refrigerant", "Refrigerant", "雪種／充注量"),
    ("temp", "Operating temperature", "工作溫度"),
    ("weight", "Weight", "重量"),
    ("dims", "Dimensions (L × W × H)", "尺寸（長 × 寬 × 高）"),
]

CONFIG = {
    "en": [
        "Drain pump",
        "UV-C germicidal lamp",
        "Stainless steel mesh filter",
        "Cold-rolled steel casing",
        "Emergency stop button",
        "Humidity sensor with 5 m signal cable",
        "86 × 86 mm LCD control panel with 8 m signal cable",
        "{plug} with 5 m cable",
        "Remote controller",
    ],
    "zh": [
        "排水泵",
        "UV-C 殺菌燈",
        "不鏽鋼隔塵網",
        "冷軋鋼機身",
        "緊急停止按鈕",
        "濕度感應器及信號線（5 米）",
        "86×86mm LCD 控制屏及信號線（8 米）",
        "英式三腳插頭及電線（5 米）",
        "遙控器",
    ],
}

CONTROL = {
    "en": [
        "Humidity setting range 20–95%",
        "Fan speed low / high",
        "Ventilation or dehumidification mode",
        "24-hour on/off timer",
        "Automatic fault detection",
        "Power-off memory",
        "WiFi app control",
        "Smart home / BMS via RS485 (Modbus)",
        "Dry contact input for an external control signal",
        "Water leak sensor port",
        "Fault alarm output (220V 6A)",
    ],
    "zh": [
        "濕度設定範圍 20–95%",
        "風速設定 低／高",
        "通風／抽濕模式切換",
        "24 小時定時開／關機",
        "自動故障偵測",
        "斷電記憶功能",
        "WiFi App 控制",
        "智能家居／BMS · RS485 (Modbus)",
        "輸入乾接點（外部控制訊號）",
        "漏水感應線接線端口",
        "故障告警輸出 (220V 6A)",
    ],
}

FEATURES = [
    {
        "img": "utc22-feature-uvc.webp",
        "en": ("UV-C germicidal lamp", "A UV-C lamp inside the unit kills 99.9% of bacteria and viruses in the air passing through."),
        "zh": ("UV-C 殺菌燈", "機內設 UV-C 殺菌燈，有效殺滅經過空氣中 99.9% 細菌和病毒。"),
    },
    {
        "img": "utc22-feature-smart-home.webp",
        "en": ("WiFi app and smart home", "Use the wall panel or the phone app. RS485 Modbus links the unit to a BMS or smart-home system."),
        "zh": ("WiFi App 及智能家居", "可用牆上 LCD 控制屏或手機 App 操作；RS485 Modbus 可接駁 BMS 及智能家居系統。"),
    },
    {
        "img": "utc22-feature-quiet.webp",
        "en": ("Quiet running", "Shock-absorbing mounts and acoustic insulation in the side panels keep the noise down."),
        "zh": ("寧靜運行", "多重防震設計，機身側板設有隔音棉，運行更寧靜。"),
    },
    {
        "img": "utc22-feature-pump.webp",
        "en": ("Built-in drain pump", "The pump lifts condensate up to 1.4 m. If water backs up, a float sensor stops the unit."),
        "zh": ("水泵自動排水", "內置排水泵，揚程達 1.4 米；浮球感應器偵測水滿即自動停機。"),
    },
]
