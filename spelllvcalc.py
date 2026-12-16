NAME = "C5=慧音:歴史は雪夜に創られる"

DATA = {
    "soloall": "全体",
    "lv": 29,

    "bullets": [
        # 1段目
        {
            "power": 5.24,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 220,
            "numbers": 25,
            "type": "質量弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": [],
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
            "type": "質量弾",
            "element": "水",
            "yangyin": "陰気",
            "criaccupper": ["爆破弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 3段目
        {
            "power": 7.85,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 0,
            "numbers": 5,
            "type": "質量弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 4段目
        {
            "power": 7.85,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 85,
            "numbers": 5,
            "type": "質量弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 5段目
        {
            "power": 9.82,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 90,
            "numbers": 4,
            "type": "御札弾",
            "element": "水",
            "yangyin": "陰気",
            "criaccupper": ["爆破弾"],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
        # 6段目
        {
            "power": 9.82,
            "rawcriacc": 10,
            "slice": 0,
            "hard": 220,
            "numbers": 4,
            "type": "質量弾",
            "element": "月",
            "yangyin": "陰気",
            "criaccupper": [],
            "mirror": "いいえ",
            "penetrate": "いいえ",
        },
    ],

    "card_type_buffs": [("質量弾", 50)],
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