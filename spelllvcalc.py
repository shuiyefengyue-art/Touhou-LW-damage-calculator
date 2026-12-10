NAME = "C5=幽香:スノウドロップスパーク"

DATA = {
    "soloall": "全体",
    "lv": 28,

    "bullets": [
        # 1段目
        {
            "power": 5.24,
            "rawcriacc": 10,
            "slice": 200,
            "hard": 0,
            "numbers": 25,
            "type": "レーザー弾",
            "element": "星",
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
            "type": "エネルギー弾",
            "element": "水",
            "yangyin": "陰気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 3段目
        {
            "power": 7.85,
            "rawcriacc": 10,
            "slice": 140,
            "hard": 0,
            "numbers": 5,
            "type": "レーザー弾",
            "element": "星",
            "yangyin": "陰気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 4段目
        {
            "power": 9.82,
            "rawcriacc": 10,
            "slice": 140,
            "hard": 0,
            "numbers": 4,
            "type": "レーザー弾",
            "element": "星",
            "yangyin": "陰気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 5段目
        {
            "power": 9.82,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 0,
            "numbers": 4,
            "type": "エネルギー弾",
            "element": "水",
            "yangyin": "陰気",
            "criaccupper": ["弾性弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 6段目
        {
            "power": 9.82,
            "rawcriacc": 10,
            "slice": 200,
            "hard": 0,
            "numbers": 4,
            "type": "レーザー弾",
            "element": "星",
            "yangyin": "陰気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
    ],

    "card_type_buffs": [("レーザー弾", 50)],
    "card_element_buffs": [("星", 50)]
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