# 📚 中国通史学习系统

<div align="center">

**一个面向中学生的交互式历史学习平台**

让历史学习更有趣、更高效！

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/dushuwei/china-history.svg)](https://github.com/dushuwei/china-history/stargazers)

[在线演示](#) | [快速开始](#快速开始) | [功能特色](#功能特色) | [截图展示](#截图展示)

</div>

---

## 📖 项目简介

中国通史学习系统是一个专为中学生设计的交互式历史学习平台。通过丰富的知识库、直观的时间轴可视化和趣味测验系统，帮助学生更好地理解和掌握中国历史。

### 🎯 核心特点

- 📚 **完整知识库** - 13个主要朝代的详细历史资料
- ⏳ **时间轴可视化** - 直观展示历史朝代演变
- 🎮 **互动测验** - 4种题型，15+道精选题目
- 📊 **学习统计** - 实时跟踪学习进度和成绩
- 🎨 **美观界面** - 现代化设计，响应式布局
- 🚀 **即时反馈** - 答题后立即显示详细解析

---

## 🌟 功能特色

### 1️⃣ 朝代总览
浏览从夏朝到清朝的13个主要朝代，每个朝代包含：
- 基本信息（建立者、都城、时间范围）
- 文化成就（文学、艺术、哲学）
- 科技发展（发明创造、技术进步）
- 著名人物（帝王、文人、军事家）
- 重大事件（战争、改革、社会变革）

### 2️⃣ 时间轴展示
- 彩色进度条显示各朝代持续时间
- 直观对比不同朝代的时间跨度
- 清晰展示历史演进脉络

### 3️⃣ 知识测验系统
提供多种题型的测验：

| 题型 | 数量 | 特点 |
|------|------|------|
| 选择题 | 9道 | 考察基础知识点 |
| 判断题 | 3道 | 快速理解验证 |
| 填空题 | 2道 | 测试记忆能力 |
| 排序题 | 2道 | 时间线理解 |

**特色功能**：
- ✅ 即时反馈 - 答题后立即显示对错
- 💡 详细解析 - 每题都有知识点说明
- 📊 积分统计 - 实时显示得分和进度
- 🎯 难度分级 - 1-5星难度标注

### 4️⃣ 学习统计
- 当前得分追踪
- 已答题数统计
- 学习进度可视化

---

## 🖼️ 截图展示

### 主界面
> 简洁美观的导航和布局

### 朝代总览
> 详细的朝代信息卡片，可展开查看完整内容

### 时间轴
> 彩色可视化的历史时间线

### 知识测验
> 互动式测验界面，支持多种题型

---

## 🚀 快速开始

### 前置要求
- Python 3.8 或更高版本
- pip 包管理器

### 安装步骤

#### 方法1：使用启动脚本（推荐）
```bash
# 克隆仓库
git clone https://github.com/dushuwei/china-history.git
cd china-history

# 一键启动
./start.sh
```

#### 方法2：手动安装
```bash
# 克隆仓库
git clone https://github.com/dushuwei/china-history.git
cd china-history

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 启动应用
streamlit run app.py
```

### 访问应用
启动后，浏览器会自动打开，或手动访问：
```
http://localhost:8502
```

---

## 📂 项目结构

```
china-history/
├── app.py                          # 主应用程序
├── start.sh                        # 快速启动脚本
├── requirements.txt                # 项目依赖
├── README.md                       # 项目说明
├── LICENSE                         # MIT许可证
│
├── data/                           # 数据目录
│   ├── models.py                   # 数据模型
│   └── dynasties/
│       └── dynasties_data.py      # 13个朝代数据
│
├── quiz/                           # 测验系统
│   └── quiz_data.py               # 测验题目
│
├── docs/                           # 文档
├── scripts/                        # 工具脚本
└── tests/                          # 测试文件
```

---

## 📚 数据内容

### 朝代覆盖
- 夏朝（约前2070-前1600）
- 商朝（前1600-前1046）
- 周朝（前1046-前256）
- 秦朝（前221-前206）
- 汉朝（前206-220）
- 三国（220-280）
- 晋朝（265-420）
- 隋朝（581-618）
- 唐朝（618-907）
- 宋朝（960-1279）
- 元朝（1271-1368）
- 明朝（1368-1644）
- 清朝（1644-1912）

### 题目示例
1. **选择题**：中国历史上第一个统一的中央集权制国家是？
2. **判断题**：郑和下西洋发生在明朝时期。
3. **填空题**：中国古代"四大名著"是指《红楼梦》、《水浒传》、《___》和《西游记》。
4. **排序题**：请将以下朝代按时间顺序排列：唐朝、秦朝、宋朝、汉朝

---

## 🎓 使用场景

### 👨‍🎓 学生自学
- 系统学习中国历史知识
- 准备历史考试复习
- 巩固课堂学习内容

### 👨‍🏫 课堂教学
- 教师辅助教学工具
- 课堂互动测验
- 知识点快速复习

### 👨‍👩‍👧 家庭教育
- 家长辅导孩子学习
- 亲子互动学习
- 培养历史学习兴趣

---

## 🔮 开发路线

### ✅ 已完成
- [x] 基础项目框架
- [x] 13个朝代数据
- [x] 15道测验题目
- [x] Web界面（Streamlit）
- [x] 朝代总览模块
- [x] 时间轴展示
- [x] 知识测验系统
- [x] 学习统计功能

### 🚧 进行中
- [ ] 改进时间轴可视化（Plotly）
- [ ] 添加更多测验题目（目标50+）
- [ ] 完善文档和教程

### 📅 计划中
- [ ] 历史人物数据库
- [ ] 历史事件详情
- [ ] 地图可视化
- [ ] 学习笔记系统
- [ ] 收藏功能
- [ ] 用户系统
- [ ] 成就系统
- [ ] AI问答功能

---

## 🤝 贡献指南

欢迎贡献！你可以通过以下方式参与：

### 贡献方式
1. 🐛 报告Bug
2. 💡 提出新功能建议
3. 📝 改进文档
4. 🎨 优化界面设计
5. 📊 添加历史数据
6. 🧪 编写测试用例
7. 🎯 设计测验题目

### 贡献步骤
1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

---

## 📝 更新日志

### v0.1.0 (2026-07-06)
- 🎉 初始版本发布
- ✨ 13个朝代完整数据
- ✨ 15道测验题目
- ✨ 基础Web界面
- ✨ 时间轴可视化
- ✨ 学习统计功能

---

## 🛠️ 技术栈

- **后端**: Python 3.8+
- **Web框架**: Streamlit 1.28+
- **数据处理**: Pandas, NumPy
- **可视化**: Plotly, Matplotlib
- **版本控制**: Git

---

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

---

## 👥 作者

- **项目创建者** - [dushuwei](https://github.com/dushuwei)

---

## 🙏 致谢

- 感谢所有为本项目提供建议和反馈的朋友
- 历史数据来源于公开的历史教材和资料
- 使用了 Streamlit 优秀的Web框架

---

## 📧 联系方式

- GitHub: [@dushuwei](https://github.com/dushuwei)
- Email: dushuwei2013@gmail.com

---

## ⭐ Star History

如果这个项目对你有帮助，请给一个 ⭐️ Star！

---

<div align="center">

**让历史学习更有趣！📚✨**

Made with ❤️ by [dushuwei](https://github.com/dushuwei)

</div>
