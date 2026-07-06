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
