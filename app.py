"""
app.py
FBISE Python PBA Practice & Weakness Finder
Main Streamlit application.

Strictly follows the Master Project Blueprint.
"""

import streamlit as st
from questions import QUESTIONS, TOPICS, get_questions_by_topic, get_question_by_id
from learning_content import LEARNING_UNITS
from diagnostics import (
    initialize_stats,
    record_objective_answer,
    record_self_assessment,
    generate_weakness_report,
    get_revision_question_ids,
    calculate_accuracy
)

# ------------------------------------------------------------
# Page configuration
# ------------------------------------------------------------
st.set_page_config(
    page_title="FBISE Python PBA Finder",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------
# Custom CSS – clean educational look
# ------------------------------------------------------------
st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
    }
    .stButton > button {
        border-radius: 8px;
        font-weight: 500;
    }
    .topic-card {
        background: white;
        padding: 1.2rem;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 0.8rem;
    }
    .diagnosis-needs {
        color: #dc2626;
        font-weight: 600;
    }
    .diagnosis-preliminary {
        color: #d97706;
        font-weight: 600;
    }
    .diagnosis-ok {
        color: #16a34a;
        font-weight: 600;
    }
    .diagnosis-na {
        color: #64748b;
        font-weight: 600;
    }
    code {
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------
# Session state initialisation
# ------------------------------------------------------------
def init_session():
    if "page" not in st.session_state:
        st.session_state.page = "home"
    if "stats" not in st.session_state:
        st.session_state.stats = initialize_stats()
    if "current_questions" not in st.session_state:
        st.session_state.current_questions = []
    if "q_index" not in st.session_state:
        st.session_state.q_index = 0
    if "selected_topic" not in st.session_state:
        st.session_state.selected_topic = "ALL"
    if "selected_difficulty" not in st.session_state:
        st.session_state.selected_difficulty = "ALL"
    if "show_answer" not in st.session_state:
        st.session_state.show_answer = False
    if "user_answer" not in st.session_state:
        st.session_state.user_answer = ""
    if "mode" not in st.session_state:
        st.session_state.mode = None

init_session()

# ------------------------------------------------------------
# Sidebar navigation
# ------------------------------------------------------------
with st.sidebar:
    st.title("🐍 FBISE  Python PBA Practice & Weakness Finder")
    st.caption("Class XII Computer Science")
    st.markdown("---")

    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()
    if st.button("📖 Learn", use_container_width=True):
        st.session_state.page = "learn"
        st.rerun()
    if st.button("✏️ Practice", use_container_width=True):
        st.session_state.page = "practice_select"
        st.rerun()
    if st.button("🔍 Weakness Finder", use_container_width=True):
        st.session_state.page = "weakness"
        st.rerun()
    if st.button("🔄 Revision", use_container_width=True):
        st.session_state.page = "revision"
        st.rerun()
    if st.button("ℹ️ About & Sources", use_container_width=True):
        st.session_state.page = "about"
        st.rerun()

    st.markdown("---")
    st.caption("Session progress is temporary.")
    if st.button("🔄 Reset Session", use_container_width=True):
        st.session_state.stats = initialize_stats()
        st.session_state.current_questions = []
        st.session_state.q_index = 0
        st.session_state.show_answer = False
        st.session_state.user_answer = ""
        st.success("Session reset.")
        st.rerun()

# ------------------------------------------------------------
# HOME PAGE
# ------------------------------------------------------------
if st.session_state.page == "home":
    st.title("FBISE Python PBA Practice & Weakness Finder")
    st.subheader("Curriculum-aligned practice for Class XII Computer Science")

    st.markdown("""
    This free educational application helps FBISE students:
    - Understand Python programming concepts
    - Practise questions similar in style and difficulty to the official PBA
    - Identify topics that need more attention
    - Revise weak areas systematically
    """)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("📖 Start Learning", use_container_width=True, type="primary"):
            st.session_state.page = "learn"
            st.rerun()
    with col2:
        if st.button("✏️ Start Practice", use_container_width=True, type="primary"):
            st.session_state.page = "practice_select"
            st.rerun()
    with col3:
        if st.button("🔍 Weakness Finder", use_container_width=True):
            st.session_state.page = "weakness"
            st.rerun()
    with col4:
        if st.button("🔄 Revision", use_container_width=True):
            st.session_state.page = "revision"
            st.rerun()

    st.markdown("---")
    st.markdown("### Topics Covered (based on official PBA practicals)")
    for tid, tname in TOPICS.items():
        st.markdown(f"- **{tname}**")

    st.info("""
    **Important**  
    All questions in this application are **original practice questions** written to match 
    the style, difficulty and learning outcomes of the official FBISE Composite PBA 
    (Inclusive Scheme of Studies 2024 – Annual Examination 2027 & onwards).  
    They are **not** official examination questions.
    """)

# ------------------------------------------------------------
# LEARN PAGE
# ------------------------------------------------------------
elif st.session_state.page == "learn":
    st.title("📖 Learning Mode")
    st.markdown("Select a topic to study short explanations, examples and common mistakes.")

    topic_options = {v: k for k, v in TOPICS.items()}
    selected_name = st.selectbox("Choose a topic", list(topic_options.keys()))
    topic_id = topic_options[selected_name]

    unit = LEARNING_UNITS.get(topic_id)
    if unit:
        st.markdown(f"### {unit['title']}")
        st.markdown(f"**Official Learning Objective:** {unit['objective']}")
        st.markdown(f"**Prerequisites:** {unit['prerequisites']}")

        st.markdown("#### Explanation")
        st.markdown(unit["explanation"])

        st.markdown("#### Example")
        st.code(unit["example"], language="python")

        st.markdown("#### Common Mistakes")
        for m in unit["common_mistakes"]:
            st.markdown(f"- {m}")

        st.caption(f"Source reference: {unit['official_source']}")

        if st.button("Practice questions on this topic"):
            st.session_state.selected_topic = topic_id
            st.session_state.page = "practice_select"
            st.rerun()

# ------------------------------------------------------------
# PRACTICE – Topic & Difficulty Selection
# ------------------------------------------------------------
elif st.session_state.page == "practice_select":
    st.title("✏️ Practice Mode")
    st.markdown("Choose what you want to practise.")

    col1, col2 = st.columns(2)
    with col1:
        topic_choice = st.selectbox(
            "Topic",
            ["ALL"] + list(TOPICS.values()),
            index=0 if st.session_state.selected_topic == "ALL" else list(TOPICS.values()).index(TOPICS.get(st.session_state.selected_topic, list(TOPICS.values())[0])) + 1
        )
    with col2:
        diff_choice = st.selectbox("Difficulty", ["ALL", "easy", "medium", "challenging"])

    if st.button("Start Practice Session", type="primary"):
        # Resolve topic_id
        if topic_choice == "ALL":
            topic_id = "ALL"
        else:
            topic_id = [k for k, v in TOPICS.items() if v == topic_choice][0]

        questions = get_questions_by_topic(topic_id if topic_id != "ALL" else None)
        if diff_choice != "ALL":
            questions = [q for q in questions if q["difficulty"] == diff_choice]

        if not questions:
            st.warning("No questions found for this combination. Try a different topic or difficulty.")
        else:
            st.session_state.current_questions = questions
            st.session_state.q_index = 0
            st.session_state.show_answer = False
            st.session_state.user_answer = ""
            st.session_state.mode = "practice"
            st.session_state.page = "practice_question"
            st.rerun()

# ------------------------------------------------------------
# PRACTICE – Question Screen
# ------------------------------------------------------------
elif st.session_state.page == "practice_question":
    questions = st.session_state.current_questions
    idx = st.session_state.q_index

    if idx >= len(questions):
        st.session_state.page = "results"
        st.rerun()

    q = questions[idx]
    st.title(f"Question {idx + 1} of {len(questions)}")
    st.caption(f"Topic: {q['topic']}  |  Difficulty: {q['difficulty'].title()}  |  Type: {q['question_type']}")

    st.markdown(f"**{q['prompt']}**")

    if q.get("code"):
        st.code(q["code"], language="python")

    # Answer input - safe way
    if "answer_box" not in st.session_state:
        st.session_state.answer_box = st.session_state.user_answer

    if q["assessment_mode"] == "objective" and q["question_type"] == "predict_output":
        st.text_area("Your answer (output):", height=100, key="answer_box")
    else:
        st.text_area("Your answer / code:", height=150, key="answer_box")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Submit Answer", type="primary"):
            st.session_state.user_answer = st.session_state.answer_box
            st.session_state.show_answer = True
            st.rerun()

    with col2:
        if st.button("Show Model Answer"):
            st.session_state.show_answer = True
            st.rerun()

    with col3:
        if st.button("Skip / Next"):
            st.session_state.q_index += 1
            st.session_state.show_answer = False
            st.session_state.user_answer = ""
            if "answer_box" in st.session_state:
                del st.session_state.answer_box
            st.rerun()

    if st.session_state.show_answer:
        st.markdown("---")
        st.markdown("### Model Answer")
        st.code(q["answer"], language="python" if q["question_type"] in ["write_code", "find_error"] else None)

        st.markdown("### Explanation")
        st.info(q["explanation"])

        if q.get("hint"):
            st.markdown(f"**Hint:** {q['hint']}")
        if q.get("common_mistake"):
            st.markdown(f"**Common Mistake:** {q['common_mistake']}")

        st.markdown("---")
        st.markdown("#### How did you do?")

        if q["assessment_mode"] == "objective":
            c1, c2 = st.columns(2)
            with c1:
                if st.button("✅ I got it correct"):
                    st.session_state.stats = record_objective_answer(st.session_state.stats, q, True)
                    st.session_state.q_index += 1
                    st.session_state.show_answer = False
                    st.session_state.user_answer = ""
                    if "answer_box" in st.session_state:
                        del st.session_state.answer_box
                    st.rerun()
            with c2:
                if st.button("❌ I got it wrong"):
                    st.session_state.stats = record_objective_answer(st.session_state.stats, q, False)
                    st.session_state.q_index += 1
                    st.session_state.show_answer = False
                    st.session_state.user_answer = ""
                    if "answer_box" in st.session_state:
                        del st.session_state.answer_box
                    st.rerun()
        else:
            c1, c2 = st.columns(2)
            with c1:
                if st.button("✅ Got It"):
                    st.session_state.stats = record_self_assessment(st.session_state.stats, q, "got_it")
                    st.session_state.q_index += 1
                    st.session_state.show_answer = False
                    st.session_state.user_answer = ""
                    if "answer_box" in st.session_state:
                        del st.session_state.answer_box
                    st.rerun()
            with c2:
                if st.button("🔄 Needs Practice"):
                    st.session_state.stats = record_self_assessment(st.session_state.stats, q, "needs_practice")
                    st.session_state.q_index += 1
                    st.session_state.show_answer = False
                    st.session_state.user_answer = ""
                    if "answer_box" in st.session_state:
                        del st.session_state.answer_box
                    st.rerun()

# ------------------------------------------------------------
# RESULTS PAGE
# ------------------------------------------------------------
elif st.session_state.page == "results":
    st.title("Session Results")
    stats = st.session_state.stats

    st.markdown(f"**Questions completed this session:** {len(stats['completed_ids'])}")

    obj = stats["objective"]
    if obj["attempted"] > 0:
        acc = calculate_accuracy(obj["correct"], obj["attempted"])
        st.metric("Objective Accuracy", f"{acc}%", f"{obj['correct']} correct out of {obj['attempted']}")

    sa = stats["self_assessment"]
    st.markdown(f"**Self-assessment:** Got It = {sa['got_it']}  |  Needs Practice = {sa['needs_practice']}")

    st.markdown("---")
    if st.button("Go to Weakness Finder"):
        st.session_state.page = "weakness"
        st.rerun()
    if st.button("Back to Home"):
        st.session_state.page = "home"
        st.rerun()

# ------------------------------------------------------------
# WEAKNESS FINDER
# ------------------------------------------------------------
elif st.session_state.page == "weakness":
    st.title("🔍 Weakness Finder")
    st.markdown("""
    This report is based only on the questions you have attempted in the current session.  
    It does **not** measure your overall Python ability.
    """)

    report = generate_weakness_report(st.session_state.stats, TOPICS)

    for item in report:
        with st.container():
            st.markdown(f"### {item['topic_name']}")
            cols = st.columns(4)
            cols[0].metric("Attempted", item["attempted"])
            cols[1].metric("Correct (obj)", item["correct"])
            cols[2].metric("Needs Practice", item["needs_practice"])
            if item["accuracy"] is not None:
                cols[3].metric("Obj. Accuracy", f"{item['accuracy']}%")

            diagnosis = item["diagnosis"]
            if diagnosis == "Needs Improvement":
                st.markdown(f"<span class='diagnosis-needs'>● {diagnosis}</span> — {item['message']}", unsafe_allow_html=True)
            elif diagnosis == "Preliminary":
                st.markdown(f"<span class='diagnosis-preliminary'>● {diagnosis}</span> — {item['message']}", unsafe_allow_html=True)
            elif diagnosis == "On Track":
                st.markdown(f"<span class='diagnosis-ok'>● {diagnosis}</span> — {item['message']}", unsafe_allow_html=True)
            else:
                st.markdown(f"<span class='diagnosis-na'>● {diagnosis}</span> — {item['message']}", unsafe_allow_html=True)
            st.markdown("---")

    st.info("At least 3 completed questions per topic are required before a preliminary diagnosis is shown.")

# ------------------------------------------------------------
# REVISION MODE
# ------------------------------------------------------------
elif st.session_state.page == "revision":
    st.title("🔄 Revision Mode")
    revision_ids = get_revision_question_ids(st.session_state.stats)

    if not revision_ids:
        st.success("You have no questions marked for revision yet. Practise more questions and mark those you find difficult.")
        if st.button("Go to Practice"):
            st.session_state.page = "practice_select"
            st.rerun()
    else:
        st.markdown(f"You have **{len(revision_ids)}** question(s) marked for revision (incorrect or Needs Practice).")

        if st.button("Start Revision Session", type="primary"):
            rev_questions = [get_question_by_id(qid) for qid in revision_ids if get_question_by_id(qid)]
            st.session_state.current_questions = rev_questions
            st.session_state.q_index = 0
            st.session_state.show_answer = False
            st.session_state.user_answer = ""
            st.session_state.mode = "revision"
            st.session_state.page = "practice_question"
            st.rerun()

# ------------------------------------------------------------
# ABOUT PAGE
# ------------------------------------------------------------
elif st.session_state.page == "about":
    st.title("About & Official Sources")
    st.markdown("""
    ### Purpose
    This application was built to help FBISE Class XII Computer Science students 
    practise Python practical skills and identify areas that need more attention.

    ### Official Curriculum Reference
    - **Document:** Final Computer Science PBA HSSC2024-27.pdf  
    - **Framework:** Composite Practical-Based Assessment (PBA)  
    - **Scheme:** Inclusive Scheme of Studies 2024 (Revised Version-I)  
    - **Applicable from:** First Annual Examination 2027 & onwards  
    - **Board:** Federal Board of Intermediate and Secondary Education (FBISE)

    ### Important Disclaimer
    All questions in this application are **original practice questions** written to align 
    with the official Student Learning Outcomes (SLOs) and the style of the official 
    model paper. They are **not** official FBISE examination questions.

    ### Design Principles
    - Understanding over memorization  
    - Honest assessment (no inflated scores)  
    - Evidence-based weakness detection  
    - Clear separation of objective and self-assessed responses  
    - Temporary session data only (no accounts, no permanent storage)

    ### Technology
    Python + Streamlit  
    Free to use and deploy on Streamlit Community Cloud.
    """)
