"""
测验题目数据
"""

QUIZ_QUESTIONS = [
    # 选择题
    {
        "id": "q001",
        "question": "中国历史上第一个统一的中央集权制国家是？",
        "type": "choice",
        "options": ["A. 夏朝", "B. 商朝", "C. 周朝", "D. 秦朝"],
        "answer": "D",
        "explanation": "秦始皇在公元前221年统一六国，建立了中国历史上第一个统一的中央集权制国家——秦朝。",
        "difficulty": 2,
        "category": "政治",
        "dynasty": "秦朝",
        "points": 10
    },
    {
        "id": "q002",
        "question": "\"贞观之治\"是哪位皇帝统治时期？",
        "type": "choice",
        "options": ["A. 唐高祖李渊", "B. 唐太宗李世民", "C. 唐玄宗李隆基", "D. 唐高宗李治"],
        "answer": "B",
        "explanation": "贞观之治是唐太宗李世民在位期间（627-649年）出现的政治清明、经济繁荣的盛世局面。",
        "difficulty": 2,
        "category": "政治",
        "dynasty": "唐朝",
        "points": 10
    },
    {
        "id": "q003",
        "question": "中国古代四大发明中，最早出现的是？",
        "type": "choice",
        "options": ["A. 造纸术", "B. 印刷术", "C. 火药", "D. 指南针"],
        "answer": "D",
        "explanation": "指南针最早出现在战国时期，称为\"司南\"。造纸术出现在汉代，印刷术和火药出现在唐宋时期。",
        "difficulty": 3,
        "category": "科技",
        "dynasty": "多个朝代",
        "points": 15
    },
    {
        "id": "q004",
        "question": "\"焚书坑儒\"发生在哪个朝代？",
        "type": "choice",
        "options": ["A. 夏朝", "B. 商朝", "C. 秦朝", "D. 汉朝"],
        "answer": "C",
        "explanation": "公元前213年和前212年，秦始皇采纳李斯建议，焚烧儒家经典，坑杀儒生，史称\"焚书坑儒\"。",
        "difficulty": 1,
        "category": "文化",
        "dynasty": "秦朝",
        "points": 10
    },
    {
        "id": "q005",
        "question": "\"康乾盛世\"指的是清朝哪几位皇帝统治时期？",
        "type": "choice",
        "options": ["A. 顺治、康熙、雍正", "B. 康熙、雍正、乾隆", "C. 雍正、乾隆、嘉庆", "D. 康熙、乾隆、嘉庆"],
        "answer": "B",
        "explanation": "康乾盛世是指清朝康熙、雍正、乾隆三代皇帝统治时期，前后长达130多年，是清朝的鼎盛时期。",
        "difficulty": 2,
        "category": "政治",
        "dynasty": "清朝",
        "points": 10
    },

    # 判断题
    {
        "id": "q006",
        "question": "司马迁是《史记》的作者。",
        "type": "truefalse",
        "options": ["正确", "错误"],
        "answer": "正确",
        "explanation": "司马迁是西汉时期的史学家，撰写了中国第一部纪传体通史《史记》。",
        "difficulty": 1,
        "category": "文化",
        "dynasty": "汉朝",
        "points": 5
    },
    {
        "id": "q007",
        "question": "郑和下西洋发生在明朝时期。",
        "type": "truefalse",
        "options": ["正确", "错误"],
        "answer": "正确",
        "explanation": "郑和下西洋发生在明朝永乐年间（1405-1433年），郑和率领船队七次远航西太平洋和印度洋。",
        "difficulty": 1,
        "category": "军事",
        "dynasty": "明朝",
        "points": 5
    },
    {
        "id": "q008",
        "question": "唐朝是中国历史上唯一由女性统治的朝代。",
        "type": "truefalse",
        "options": ["正确", "错误"],
        "answer": "错误",
        "explanation": "虽然武则天在唐朝期间称帝，建立武周，但唐朝本身不是由女性建立的。而且历史上还有其他女性掌权的情况，如慈禧太后。",
        "difficulty": 2,
        "category": "政治",
        "dynasty": "唐朝",
        "points": 10
    },

    # 填空题
    {
        "id": "q009",
        "question": "\"卧薪尝胆\"的故事主人公是春秋时期的___国国王。",
        "type": "fill",
        "options": None,
        "answer": "越",
        "explanation": "卧薪尝胆的故事主人公是越王勾践。他被吴王夫差打败后忍辱负重，最终复国成功。",
        "difficulty": 2,
        "category": "历史故事",
        "dynasty": "周朝",
        "points": 10
    },
    {
        "id": "q010",
        "question": "中国古代\"四大名著\"是指《红楼梦》、《水浒传》、《___》和《西游记》。",
        "type": "fill",
        "options": None,
        "answer": "三国演义",
        "explanation": "中国古代四大名著是《红楼梦》、《三国演义》、《水浒传》和《西游记》。",
        "difficulty": 1,
        "category": "文化",
        "dynasty": "明清",
        "points": 5
    },

    # 时间排序题
    {
        "id": "q011",
        "question": "请将以下朝代按时间顺序排列：唐朝、秦朝、宋朝、汉朝",
        "type": "sort",
        "options": ["唐朝", "秦朝", "宋朝", "汉朝"],
        "answer": "秦朝,汉朝,唐朝,宋朝",
        "explanation": "正确的时间顺序是：秦朝（前221-前206）→ 汉朝（前206-220）→ 唐朝（618-907）→ 宋朝（960-1279）。",
        "difficulty": 2,
        "category": "时间线",
        "dynasty": "多个朝代",
        "points": 15
    },
    {
        "id": "q012",
        "question": "请将以下事件按时间顺序排列：鸦片战争、郑和下西洋、秦统一六国、丝绸之路开通",
        "type": "sort",
        "options": ["鸦片战争", "郑和下西洋", "秦统一六国", "丝绸之路开通"],
        "answer": "秦统一六国,丝绸之路开通,郑和下西洋,鸦片战争",
        "explanation": "正确顺序：秦统一六国（前221年）→ 丝绸之路开通（汉武帝时期）→ 郑和下西洋（明朝1405年）→ 鸦片战争（1840年）。",
        "difficulty": 3,
        "category": "时间线",
        "dynasty": "多个朝代",
        "points": 20
    },

    # 更多选择题
    {
        "id": "q013",
        "question": "\"赤壁之战\"中，联合抗曹的两方是？",
        "type": "choice",
        "options": ["A. 刘备和袁绍", "B. 孙权和刘备", "C. 孙权和袁绍", "D. 刘备和曹操"],
        "answer": "B",
        "explanation": "赤壁之战（208年）中，孙权和刘备联合抗曹，最终以火攻大败曹操八十万大军。",
        "difficulty": 2,
        "category": "军事",
        "dynasty": "三国",
        "points": 10
    },
    {
        "id": "q014",
        "question": "以下哪位不是\"唐宋八大家\"之一？",
        "type": "choice",
        "options": ["A. 苏轼", "B. 王安石", "C. 李白", "D. 柳宗元"],
        "answer": "C",
        "explanation": "唐宋八大家是指唐代的韩愈、柳宗元和宋代的苏轼、苏洵、苏辙、欧阳修、王安石、曾巩。李白是诗人，不在八大家之列。",
        "difficulty": 3,
        "category": "文化",
        "dynasty": "唐宋",
        "points": 15
    },
    {
        "id": "q015",
        "question": "\"靖康之耻\"指的是哪个朝代被哪个民族攻破？",
        "type": "choice",
        "options": ["A. 唐朝被突厥攻破", "B. 北宋被金国攻破", "C. 明朝被清朝攻破", "D. 南宋被蒙古攻破"],
        "answer": "B",
        "explanation": "靖康之耻发生在1126-1127年，金国攻破北宋都城开封，俘虏宋徽宗、宋钦宗等皇室成员，北宋灭亡。",
        "difficulty": 3,
        "category": "军事",
        "dynasty": "宋朝",
        "points": 15
    },

    # 更多选择题
    {
        "id": "q016",
        "question": "孔子是哪个学派的创始人？",
        "type": "choice",
        "options": ["A. 道家", "B. 儒家", "C. 法家", "D. 墨家"],
        "answer": "B",
        "explanation": "孔子是儒家学派的创始人，他的思想影响中国两千多年，被尊为"万世师表"。",
        "difficulty": 1,
        "category": "文化",
        "dynasty": "周朝",
        "points": 5
    },
    {
        "id": "q017",
        "question": "\"虎门销烟\"的主要人物是谁？",
        "type": "choice",
        "options": ["A. 林则徐", "B. 曾国藩", "C. 李鸿章", "D. 左宗棠"],
        "answer": "A",
        "explanation": "1839年，林则徐在广州虎门海滩当众销毁鸦片，史称"虎门销烟"，表明了中国人民反抗外国侵略的决心。",
        "difficulty": 2,
        "category": "历史事件",
        "dynasty": "清朝",
        "points": 10
    },
    {
        "id": "q018",
        "question": "中国古代\"四大发明\"不包括以下哪项？",
        "type": "choice",
        "options": ["A. 造纸术", "B. 印刷术", "C. 火药", "D. 瓷器"],
        "answer": "D",
        "explanation": "中国古代四大发明是：造纸术、印刷术、火药和指南针。瓷器虽然也是中国的伟大发明，但不在四大发明之列。",
        "difficulty": 2,
        "category": "科技",
        "dynasty": "多个朝代",
        "points": 10
    },
    {
        "id": "q019",
        "question": "\"三顾茅庐\"中，刘备三次拜访的是谁？",
        "type": "choice",
        "options": ["A. 关羽", "B. 张飞", "C. 诸葛亮", "D. 赵云"],
        "answer": "C",
        "explanation": "\"三顾茅庐\"讲的是刘备三次前往隆中拜访诸葛亮，最终请得诸葛亮出山辅佐，成就大业的故事。",
        "difficulty": 1,
        "category": "历史故事",
        "dynasty": "三国",
        "points": 5
    },
    {
        "id": "q020",
        "question": "\"开元盛世\"是哪位皇帝在位时期？",
        "type": "choice",
        "options": ["A. 唐高祖", "B. 唐太宗", "C. 唐玄宗", "D. 唐高宗"],
        "answer": "C",
        "explanation": "\"开元盛世\"是唐玄宗李隆基在位初期（713-741年）出现的盛世局面，是唐朝的鼎盛时期。",
        "difficulty": 2,
        "category": "政治",
        "dynasty": "唐朝",
        "points": 10
    },
    {
        "id": "q021",
        "question": "\"丝绸之路\"是在哪个朝代开辟的？",
        "type": "choice",
        "options": ["A. 秦朝", "B. 汉朝", "C. 唐朝", "D. 明朝"],
        "answer": "B",
        "explanation": "丝绸之路是在汉朝时期，由张骞出使西域后逐渐形成的东西方贸易通道。",
        "difficulty": 2,
        "category": "经济",
        "dynasty": "汉朝",
        "points": 10
    },
    {
        "id": "q022",
        "question": "被誉为\"书圣\"的是哪位书法家？",
        "type": "choice",
        "options": ["A. 颜真卿", "B. 柳公权", "C. 王羲之", "D. 欧阳询"],
        "answer": "C",
        "explanation": "王羲之是东晋时期著名书法家，被誉为"书圣"，其代表作《兰亭序》被称为"天下第一行书"。",
        "difficulty": 2,
        "category": "文化",
        "dynasty": "晋朝",
        "points": 10
    },

    # 更多判断题
    {
        "id": "q023",
        "question": "孔子是春秋时期的思想家和教育家。",
        "type": "truefalse",
        "options": ["正确", "错误"],
        "answer": "正确",
        "explanation": "孔子生活在春秋时期，是中国古代伟大的思想家和教育家，儒家学派创始人。",
        "difficulty": 1,
        "category": "文化",
        "dynasty": "周朝",
        "points": 5
    },
    {
        "id": "q024",
        "question": "\"虎门销烟\"发生在鸦片战争之后。",
        "type": "truefalse",
        "options": ["正确", "错误"],
        "answer": "错误",
        "explanation": "虎门销烟发生在1839年，鸦片战争开始于1840年。虎门销烟是鸦片战争的导火索之一。",
        "difficulty": 2,
        "category": "历史事件",
        "dynasty": "清朝",
        "points": 10
    },
    {
        "id": "q025",
        "question": "诸葛亮是三国时期蜀汉的丞相。",
        "type": "truefalse",
        "options": ["正确", "错误"],
        "answer": "正确",
        "explanation": "诸葛亮在刘备去世后，担任蜀汉丞相，辅佐刘禅，主持朝政。",
        "difficulty": 1,
        "category": "政治",
        "dynasty": "三国",
        "points": 5
    },
    {
        "id": "q026",
        "question": "康熙皇帝是清朝在位时间最长的皇帝。",
        "type": "truefalse",
        "options": ["正确", "错误"],
        "answer": "正确",
        "explanation": "康熙在位61年（1661-1722年），是清朝乃至中国历史上在位时间最长的皇帝。",
        "difficulty": 2,
        "category": "政治",
        "dynasty": "清朝",
        "points": 10
    },

    # 更多填空题
    {
        "id": "q027",
        "question": "\"鞠躬尽瘁，死而后已\"这句名言出自___。",
        "type": "fill",
        "options": None,
        "answer": "诸葛亮",
        "explanation": "\"鞠躬尽瘁，死而后已\"出自诸葛亮的《后出师表》，表达了他对蜀汉忠心耿耿、全力以赴的决心。",
        "difficulty": 2,
        "category": "文化",
        "dynasty": "三国",
        "points": 10
    },
    {
        "id": "q028",
        "question": "被誉为\"天下第一行书\"的是王羲之的___。",
        "type": "fill",
        "options": None,
        "answer": "兰亭序",
        "explanation": "《兰亭序》是王羲之的代表作，被誉为"天下第一行书"，是中国书法艺术的巅峰之作。",
        "difficulty": 2,
        "category": "文化",
        "dynasty": "晋朝",
        "points": 10
    },
    {
        "id": "q029",
        "question": "\"苟利国家生死以，岂因祸福避趋之\"是民族英雄___的名言。",
        "type": "fill",
        "options": None,
        "answer": "林则徐",
        "explanation": "这是林则徐的名言，表达了他为国家利益不惧个人祸福的爱国情怀。",
        "difficulty": 2,
        "category": "历史人物",
        "dynasty": "清朝",
        "points": 10
    },

    # 更多排序题
    {
        "id": "q030",
        "question": "请将以下历史人物按出生时间排序：孔子、秦始皇、李白、康熙",
        "type": "sort",
        "options": ["孔子", "秦始皇", "李白", "康熙"],
        "answer": "孔子,秦始皇,李白,康熙",
        "explanation": "正确顺序：孔子（前551年）→ 秦始皇（前259年）→ 李白（701年）→ 康熙（1654年）。",
        "difficulty": 3,
        "category": "时间线",
        "dynasty": "多个朝代",
        "points": 20
    },
    {
        "id": "q031",
        "question": "请将以下朝代按建立时间排序：明朝、隋朝、清朝、元朝",
        "type": "sort",
        "options": ["明朝", "隋朝", "清朝", "元朝"],
        "answer": "隋朝,元朝,明朝,清朝",
        "explanation": "正确顺序：隋朝（581年）→ 元朝（1271年）→ 明朝（1368年）→ 清朝（1644年）。",
        "difficulty": 2,
        "category": "时间线",
        "dynasty": "多个朝代",
        "points": 15
    }
]


# 题目类型说明
QUIZ_TYPES = {
    "choice": "选择题",
    "truefalse": "判断题",
    "fill": "填空题",
    "sort": "排序题"
}

# 难度等级
DIFFICULTY_LEVELS = {
    1: "简单",
    2: "中等",
    3: "困难",
    4: "很难",
    5: "极难"
}
