NAME = "A8&永琳:天網蜘網捕蝶の法　密葬"

DATA = {
    "soloall": "全体",
    "lv": 30,

    "bullets": [
        # 1段目
        {
            "power": 5.45,
            "rawcriacc": 10,
            "slice": 140,
            "hard": 0,
            "numbers": 21,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 2段目
        {
            "power": 7.85,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 0,
            "numbers": 5,
            "type": "レーザー弾",
            "element": "日",
            "yangyin": "陰気",
            "criaccupper": ["精密弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 3段目
        {
            "power": 8.51,
            "rawcriacc": 10,
            "slice": 100,
            "hard": 0,
            "numbers": 5,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 4段目
        {
            "power": 9.16,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 0,
            "numbers": 5,
            "type": "レーザー弾",
            "element": "日",
            "yangyin": "陰気",
            "criaccupper": ["精密弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 5段目
        {
            "power": 9.82,
            "rawcriacc": 10,
            "slice": 100,
            "hard": 0,
            "numbers": 5,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": ["精密弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 6段目
        {
            "power": 10.47,
            "rawcriacc": 10,
            "slice": 140,
            "hard": 0,
            "numbers": 5,
            "type": "尖弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
    ],

    "card_type_buffs": [("尖弾", 45)],
    "card_element_buffs": [("月", 50)]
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