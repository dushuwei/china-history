"""
重大历史事件数据
"""

HISTORICAL_EVENTS = [
    {
        "id": "unify_six_states",
        "title": "秦始皇统一六国",
        "year": -221,
        "dynasty": "秦朝",
        "category": "政治",
        "description": """
        公元前221年，秦王嬴政完成统一六国的大业，建立了中国历史上第一个统一的中央集权制国家。
        秦国从公元前230年开始，用了10年时间，先后灭韩、赵、魏、楚、燕、齐六国，结束了春秋战国500多年的分裂局面。
        """,
        "impact": "开创了中国统一的多民族国家的历史，确立了中央集权的政治体制，影响中国两千多年。",
        "related_people": ["秦始皇", "李斯", "王翦"],
        "related_events": ["建立郡县制", "统一文字货币", "修建长城"],
        "significance": 5
    },
    {
        "id": "burning_books",
        "title": "焚书坑儒",
        "year": -213,
        "dynasty": "秦朝",
        "category": "文化",
        "description": """
        公元前213年和前212年，秦始皇采纳李斯的建议，焚烧儒家经典和诸子百家的书籍，
        坑杀460余名儒生，史称"焚书坑儒"。此举意在统一思想，加强思想控制。
        """,
        "impact": "摧残了文化，造成了大量古籍的损失，但也客观上促进了思想的统一。",
        "related_people": ["秦始皇", "李斯"],
        "related_events": ["秦朝统一"],
        "significance": 4
    },
    {
        "id": "silk_road",
        "title": "丝绸之路开通",
        "year": -138,
        "dynasty": "汉朝",
        "category": "经济",
        "description": """
        公元前138年，汉武帝派遣张骞出使西域，开辟了连接东西方的贸易通道。
        丝绸之路从长安出发，经河西走廊，通过中亚，最远到达欧洲，成为古代东西方文明交流的重要通道。
        """,
        "impact": "促进了东西方经济、文化交流，传播了中国的丝绸、瓷器、茶叶等商品和四大发明。",
        "related_people": ["张骞", "汉武帝"],
        "related_events": ["汉武帝西域政策"],
        "significance": 5
    },
    {
        "id": "battle_of_red_cliffs",
        "title": "赤壁之战",
        "year": 208,
        "dynasty": "三国",
        "category": "军事",
        "description": """
        公元208年，曹操率领号称80万大军南下，孙权和刘备联军在赤壁（今湖北省）以火攻大败曹军。
        这场战役奠定了三国鼎立的基础。
        """,
        "impact": "确立了三国鼎立的格局，是中国历史上以少胜多的著名战例。",
        "related_people": ["曹操", "刘备", "孙权", "诸葛亮", "周瑜"],
        "related_events": ["三国鼎立"],
        "significance": 4
    },
    {
        "id": "kaiyuan_prosperity",
        "title": "开元盛世",
        "year": 713,
        "dynasty": "唐朝",
        "category": "政治",
        "description": """
        唐玄宗李隆基在位初期（713-741年），政治清明，经济繁荣，文化昌盛，
        国力强盛，史称"开元盛世"。这是唐朝最辉煌的时期，也是中国封建社会的巅峰。
        """,
        "impact": "唐朝国力达到巅峰，长安成为世界性大都市，文化影响远播海外。",
        "related_people": ["唐玄宗", "姚崇", "宋璟"],
        "related_events": ["安史之乱"],
        "significance": 5
    },
    {
        "id": "an_shi_rebellion",
        "title": "安史之乱",
        "year": 755,
        "dynasty": "唐朝",
        "category": "军事",
        "description": """
        公元755年，安禄山和史思明发动叛乱，战乱持续8年。
        虽然最终被平定，但唐朝从此由盛转衰，藩镇割据局面形成。
        """,
        "impact": "标志着唐朝由盛转衰的转折点，中央权力削弱，地方藩镇势力增强。",
        "related_people": ["安禄山", "史思明", "唐玄宗", "郭子仪"],
        "related_events": ["开元盛世", "藩镇割据"],
        "significance": 5
    },
    {
        "id": "wang_anshi_reform",
        "title": "王安石变法",
        "year": 1069,
        "dynasty": "宋朝",
        "category": "政治",
        "description": """
        公元1069年，宋神宗任用王安石进行变法，推行青苗法、募役法、农田水利法等新法，
        试图通过改革来增强国力。但遭到保守派强烈反对，最终失败。
        """,
        "impact": "虽然变法失败，但其改革思想影响深远，是中国古代重要的改革尝试。",
        "related_people": ["王安石", "宋神宗", "司马光"],
        "related_events": ["新旧党争"],
        "significance": 4
    },
    {
        "id": "zheng_he_voyages",
        "title": "郑和下西洋",
        "year": 1405,
        "dynasty": "明朝",
        "category": "经济",
        "description": """
        1405-1433年间，郑和率领庞大船队七次远航，访问了东南亚、南亚、西亚和东非等30多个国家和地区。
        船队最多时有200多艘船，2.7万多人，规模空前。
        """,
        "impact": "展示了明朝的国力，促进了中国与海外各国的友好关系和经济文化交流，比欧洲大航海时代早近一个世纪。",
        "related_people": ["郑和", "明成祖"],
        "related_events": ["明朝海禁政策"],
        "significance": 5
    },
    {
        "id": "opium_war",
        "title": "鸦片战争",
        "year": 1840,
        "dynasty": "清朝",
        "category": "军事",
        "description": """
        1840-1842年，英国为打开中国市场，以中国禁烟为借口发动侵略战争。
        清政府战败，被迫签订《南京条约》，割让香港，赔款2100万银元，开放五口通商。
        """,
        "impact": "中国开始沦为半殖民地半封建社会，是中国近代史的开端。",
        "related_people": ["林则徐", "道光帝"],
        "related_events": ["虎门销烟", "《南京条约》"],
        "significance": 5
    },
    {
        "id": "taiping_rebellion",
        "title": "太平天国运动",
        "year": 1851,
        "dynasty": "清朝",
        "category": "政治",
        "description": """
        1851-1864年，洪秀全领导的农民起义，建立太平天国，定都天京（南京）。
        起义军曾占领长江中下游大片地区，但最终被清军和外国侵略者联合镇压。
        """,
        "impact": "沉重打击了清朝统治和封建制度，是中国历史上规模最大的农民起义。",
        "related_people": ["洪秀全", "石达开", "曾国藩", "李鸿章"],
        "related_events": ["天京事变", "洋务运动"],
        "significance": 4
    }
]


# 事件分类
EVENT_CATEGORIES = {
    "政治": "政治事件",
    "军事": "军事战争",
    "经济": "经济贸易",
    "文化": "文化教育",
    "科技": "科技发明"
}
