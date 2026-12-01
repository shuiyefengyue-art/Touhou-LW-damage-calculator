NAME = "LS.1霊夢:夢想の第六弾　紅魔塔小町"

DATA = {
    "soloall": "全体",
    "lv": 27,

    "bullets": [
        # 1段目
        {
            "power": 5.45,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 220,
            "numbers": 30,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陽気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 2段目
        {
            "power": 6.55,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 0,
            "numbers": 6,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陽気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 3段目
        {
            "power": 8.18,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 140,
            "numbers": 4,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陽気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 4段目
        {
            "power": 8.73,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 0,
            "numbers": 3,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陽気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 5段目
        {
            "power": 19.64,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 140,
            "numbers": 1,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陽気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 6段目
        {
            "power": 13.09,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 220,
            "numbers": 1,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陽気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
    ],

    "card_type_buffs": [],
    "card_element_buffs": [("月", 90), ("木", 90)]
}


for bi, bullet in enumerate(DATA["bullets"]):
    bullet["rawacc"] = [80, 80, 80, 80, 80, 80][bi]


lawcp = (
    sum(
        bullet["power"]
        * bullet["rawacc"] / 100
        * (
            1
            + bullet["rawcriacc"] / 100
        )
        * bullet["numbers"]
        * (
            1
            + DATA["lv"] / 100
        )
        for bullet in DATA["bullets"]
    )
)

print(lawcp)