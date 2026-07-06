"""
中国通史学习系统 - 主应用
"""
import streamlit as st
import sys
from pathlib import Path

# 添加项目路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from data.dynasties.dynasties_data import DYNASTIES
from quiz.quiz_data import QUIZ_QUESTIONS

# 页面配置
st.set_page_config(
    page_title="中国通史学习系统",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
    }
    .dynasty-card {
        padding: 20px;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: 10px 0;
    }
    .quiz-card {
        padding: 15px;
        border: 2px solid #667eea;
        border-radius: 8px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# 标题
st.title("📚 中国通史学习系统")
st.markdown("### 让历史学习更有趣、更高效")

# 导航标签
tab1, tab2, tab3, tab4 = st.tabs(["🏛️ 朝代总览", "⏳ 时间轴", "📝 知识测验", "📖 学习笔记"])

# === 标签1: 朝代总览 ===
with tab1:
    st.header("🏛️ 中国历代朝代")

    # 时期筛选
    periods = ["全部", "远古时代", "先秦时期", "秦汉时期", "魏晋南北朝",
               "隋唐时期", "宋元时期", "明清时期"]
    selected_period = st.selectbox("选择历史时期", periods)

    # 显示朝代卡片
    cols = st.columns(2)

    for idx, dynasty in enumerate(DYNASTIES):
        col_idx = idx % 2

        with cols[col_idx]:
            with st.expander(f"**{dynasty['name']}** ({dynasty['start_year']}-{dynasty['end_year']})", expanded=False):
                st.markdown(f"""
                **建立者**: {dynasty['founder']}
                **都城**: {dynasty['capital']}
                **持续时间**: {dynasty['end_year'] - dynasty['start_year']} 年

                **简介**:
                {dynasty['description']}

                **文化成就**:
                {', '.join(dynasty['culture'])}

                **科技发展**:
                {', '.join(dynasty['technology'])}

                **著名人物**:
                {', '.join(dynasty['famous_people'])}

                **重大事件**:
                {', '.join(dynasty['major_events'])}
                """)

# === 标签2: 时间轴 ===
with tab2:
    st.header("⏳ 历史时间轴")

    st.info("🚧 时间轴可视化功能开发中...")

    # 简单的文字时间轴
    st.subheader("朝代时间线")

    for dynasty in DYNASTIES:
        duration = dynasty['end_year'] - dynasty['start_year']

        # 创建进度条样式的时间线
        st.markdown(f"""
        <div style='padding: 10px; margin: 5px 0; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
                    border-radius: 5px; color: white;'>
            <strong>{dynasty['name']}</strong> ({dynasty['start_year']} - {dynasty['end_year']})
            <br>
            <small>持续 {duration} 年 | 都城: {dynasty['capital']}</small>
        </div>
        """, unsafe_allow_html=True)

# === 标签3: 知识测验 ===
with tab3:
    st.header("📝 历史知识测验")

    # 初始化会话状态
    if 'score' not in st.session_state:
        st.session_state.score = 0
    if 'answered' not in st.session_state:
        st.session_state.answered = set()

    # 测验类型选择
    quiz_type = st.selectbox(
        "选择题目类型",
        ["全部题型", "选择题", "判断题", "填空题", "排序题"]
    )

    type_map = {
        "全部题型": None,
        "选择题": "choice",
        "判断题": "truefalse",
        "填空题": "fill",
        "排序题": "sort"
    }

    # 筛选题目
    filtered_questions = QUIZ_QUESTIONS
    if type_map[quiz_type]:
        filtered_questions = [q for q in QUIZ_QUESTIONS if q['type'] == type_map[quiz_type]]

    st.write(f"共有 {len(filtered_questions)} 道题目")
    st.write(f"当前得分: {st.session_state.score}")

    # 显示题目
    for idx, question in enumerate(filtered_questions):
        q_id = question['id']

        st.markdown(f"### 第 {idx + 1} 题 ({question['difficulty']}⭐)")
        st.markdown(f"**{question['question']}**")

        if q_id not in st.session_state.answered:
            if question['type'] == 'choice':
                user_answer = st.radio(
                    "请选择答案:",
                    question['options'],
                    key=f"q_{q_id}"
                )

                if st.button(f"提交答案", key=f"submit_{q_id}"):
                    correct_answer = question['answer']
                    user_choice = user_answer[0]  # 获取 A/B/C/D

                    if user_choice == correct_answer:
                        st.success("✅ 回答正确！")
                        st.session_state.score += question['points']
                    else:
                        st.error(f"❌ 回答错误。正确答案是: {correct_answer}")

                    st.info(f"💡 解析: {question['explanation']}")
                    st.session_state.answered.add(q_id)
                    st.rerun()

            elif question['type'] == 'truefalse':
                user_answer = st.radio(
                    "请选择:",
                    ["正确", "错误"],
                    key=f"q_{q_id}"
                )

                if st.button(f"提交答案", key=f"submit_{q_id}"):
                    if user_answer == question['answer']:
                        st.success("✅ 回答正确！")
                        st.session_state.score += question['points']
                    else:
                        st.error(f"❌ 回答错误。正确答案是: {question['answer']}")

                    st.info(f"💡 解析: {question['explanation']}")
                    st.session_state.answered.add(q_id)
                    st.rerun()

            elif question['type'] == 'fill':
                user_answer = st.text_input("请输入答案:", key=f"q_{q_id}")

                if st.button(f"提交答案", key=f"submit_{q_id}"):
                    if user_answer.strip() == question['answer']:
                        st.success("✅ 回答正确！")
                        st.session_state.score += question['points']
                    else:
                        st.error(f"❌ 回答错误。正确答案是: {question['answer']}")

                    st.info(f"💡 解析: {question['explanation']}")
                    st.session_state.answered.add(q_id)
                    st.rerun()
        else:
            st.success("✅ 已答题")
            st.info(f"💡 {question['explanation']}")

        st.markdown("---")

    # 重置按钮
    if st.button("🔄 重新开始测验"):
        st.session_state.score = 0
        st.session_state.answered = set()
        st.rerun()

# === 标签4: 学习笔记 ===
with tab4:
    st.header("📖 学习笔记")

    st.info("🚧 笔记功能开发中...")

    st.markdown("""
    ### 即将推出的功能：
    - 📝 记录学习笔记
    - ⭐ 收藏重要知识点
    - 📊 查看学习进度
    - 🏆 成就系统
    """)

# 侧边栏
with st.sidebar:
    st.header("📊 学习统计")
    st.metric("当前得分", st.session_state.get('score', 0))
    st.metric("已答题数", len(st.session_state.get('answered', set())))
    st.metric("总题数", len(QUIZ_QUESTIONS))

    st.markdown("---")

    st.header("🎯 快速导航")
    st.markdown("""
    - 🏛️ 浏览各朝代历史
    - ⏳ 查看历史时间轴
    - 📝 参加知识测验
    - 📖 记录学习笔记
    """)

    st.markdown("---")

    st.markdown("""
    ### 关于本系统
    中国通史学习系统旨在帮助中学生更好地学习中国历史，
    通过交互式的学习方式，让历史知识更生动有趣。

    📚 **版本**: v0.1.0
    💻 **技术**: Python + Streamlit
    """)
