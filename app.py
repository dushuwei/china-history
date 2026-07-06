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
from data.people.people_data import HISTORICAL_FIGURES
from data.events.events_data import HISTORICAL_EVENTS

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
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["🏛️ 朝代总览", "👤 历史人物", "📜 历史事件", "⏳ 时间轴", "📝 知识测验", "📖 学习笔记"])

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

# === 标签2: 历史人物 ===
with tab2:
    st.header("👤 历史人物")

    st.markdown("浏览中国历史上的杰出人物，了解他们的生平事迹和伟大成就。")

    # 人物分类筛选
    categories = ["全部"] + list(set([p['category'] for p in HISTORICAL_FIGURES]))
    selected_category = st.selectbox("选择人物类型", categories)

    # 筛选人物
    filtered_figures = HISTORICAL_FIGURES
    if selected_category != "全部":
        filtered_figures = [p for p in HISTORICAL_FIGURES if p['category'] == selected_category]

    st.write(f"共有 {len(filtered_figures)} 位历史人物")

    # 显示人物卡片
    cols = st.columns(2)

    for idx, person in enumerate(filtered_figures):
        col_idx = idx % 2

        with cols[col_idx]:
            # 计算生卒年份显示
            if person['birth_year'] and person['death_year']:
                if person['birth_year'] < 0:
                    lifespan = f"前{abs(person['birth_year'])}-前{abs(person['death_year'])}年" if person['death_year'] < 0 else f"前{abs(person['birth_year'])}-{person['death_year']}年"
                else:
                    lifespan = f"{person['birth_year']}-{person['death_year']}年"
            else:
                lifespan = "生卒年不详"

            with st.expander(f"**{person['name']}** ({person['title']})", expanded=False):
                st.markdown(f"""
                **朝代**: {person['dynasty']}
                **类型**: {person['category']}
                **生卒**: {lifespan}

                **人物简介**:
                {person['biography']}

                **主要成就**:
                """)
                for achievement in person['achievements']:
                    st.markdown(f"- {achievement}")

                if person['famous_quotes']:
                    st.markdown("**名言警句**:")
                    for quote in person['famous_quotes']:
                        st.info(f"💬 {quote}")

                st.markdown(f"**相关事件**: {', '.join(person['related_events'])}")

# === 标签3: 历史事件 ===
with tab3:
    st.header("📜 重大历史事件")

    st.markdown("探索中国历史上的重大事件，了解它们的背景、经过和影响。")

    # 事件分类筛选
    event_categories = ["全部"] + list(set([e['category'] for e in HISTORICAL_EVENTS]))
    selected_event_category = st.selectbox("选择事件类型", event_categories)

    # 筛选事件
    filtered_events = HISTORICAL_EVENTS
    if selected_event_category != "全部":
        filtered_events = [e for e in HISTORICAL_EVENTS if e['category'] == selected_event_category]

    # 按时间排序
    filtered_events = sorted(filtered_events, key=lambda x: x['year'])

    st.write(f"共有 {len(filtered_events)} 个重大历史事件")

    # 显示事件卡片
    for event in filtered_events:
        # 格式化年份显示
        if event['year'] < 0:
            year_display = f"公元前{abs(event['year'])}年"
        else:
            year_display = f"公元{event['year']}年"

        # 重要程度星级
        stars = "⭐" * event['significance']

        with st.expander(f"**{event['title']}** ({year_display}) {stars}", expanded=False):
            st.markdown(f"""
            **时间**: {year_display}
            **朝代**: {event['dynasty']}
            **类型**: {event['category']}
            **重要程度**: {stars} ({event['significance']}/5)

            **事件描述**:
            {event['description']}

            **历史影响**:
            {event['impact']}

            **相关人物**: {', '.join(event['related_people'])}

            **相关事件**: {', '.join(event['related_events'])}
            """)

# === 标签4: 时间轴 ===
with tab4:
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

# === 标签5: 知识测验 ===
with tab5:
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

# === 标签6: 学习笔记 ===
with tab6:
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
