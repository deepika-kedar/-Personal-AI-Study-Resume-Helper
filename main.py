import streamlit as st
from ai_engine import ask_ai
from dashboard import create_tables, save_learning, get_learning_history
from interview import generate_interview_question, evaluate_interview_answer
from skill_assessment import assess_python_skill
from resume_builder import build_resume_pdf

st.set_page_config(
    page_title="Personal AI Study & Resume Helper",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #080D1B, #111A30, #17132D); color: #F8FAFC; }
[data-testid="stSidebar"] { background: #0B1020; border-right: 1px solid #252D48; }
h1, h2, h3 { color: #FFFFFF !important; }
p, label, span { color: #CBD5E1; }
.stButton > button, .stDownloadButton > button {
    background: linear-gradient(90deg, #7C3AED, #4F46E5);
    color: white; border: 0; border-radius: 12px; padding: 10px 22px;
    font-weight: 600;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: linear-gradient(90deg, #9333EA, #6366F1);
    box-shadow: 0 0 18px #8B5CF6; color: white;
}
div[data-testid="stMetric"] { background: #151D32; border: 1px solid #303A59; padding: 18px; border-radius: 16px; }
div[data-testid="stTextArea"] textarea, div[data-testid="stTextInput"] input {
    background-color: #10182B; color: #F8FAFC;
}
.hero {
    background: linear-gradient(120deg, #31205F, #172554);
    padding: 26px; border-radius: 18px; border: 1px solid #6D4BC3;
    margin-bottom: 18px;
}
.small-muted { color: #A5B4FC; }
</style>
""", unsafe_allow_html=True)

create_tables()

st.sidebar.markdown("## 🎓 Personal AI Workspace")
st.sidebar.caption("Learn • Build • Prepare")
menu = st.sidebar.radio(
    "Navigate",
    ["Home", "Study Assistant", "Resume Helper", "Skill Assessment", "AI Interview", "Student Dashboard"],
)
st.sidebar.markdown("---")
st.sidebar.caption("Your AI Developer learning companion")

def hero(title, subtitle):
    st.markdown(
        f'<div class="hero"><h1>{title}</h1><p class="small-muted">{subtitle}</p></div>',
        unsafe_allow_html=True,
    )

if menu == "Home":
    hero("Welcome to Your AI Workspace ✨", "Learn smarter. Build skills. Prepare for your future.")
    st.subheader("Your workspace")
    c1, c2, c3 = st.columns(3)
    c1.info("📚 **Study Assistant**\n\nAsk questions and learn concepts with AI.")
    c2.info("📄 **Resume Helper**\n\nPrepare a clean, professional resume PDF.")
    c3.info("🎯 **Skill Assessment**\n\nGet feedback on your Python answers.")
    history = get_learning_history()
    a, b, c = st.columns(3)
    a.metric("Learning sessions", len(history))
    b.metric("AI learning", "Ready")
    c.metric("Career goal", "AI Developer")
    st.success("Your AI Developer journey starts here. Keep learning every day!")

elif menu == "Study Assistant":
    hero("🤖 AI Study Assistant", "Your personal AI tutor — ask in English or Marathi.")
    st.caption("Example: Explain Python for loops in simple Marathi with an example.")
    question = st.text_area("What would you like to learn today?", height=130, key="study_question")
    if st.button("✨ Ask AI", use_container_width=True):
        if not question.strip():
            st.warning("Please enter a question first.")
        else:
            with st.spinner("AI is preparing your explanation..."):
                answer = ask_ai(
                    "You are a friendly beginner-level programming and AI tutor. "
                    "Explain clearly and step by step. Use simple Marathi + English when the user asks in Marathi. "
                    "Include a small example where useful.\n\nStudent question:\n" + question
                )
            st.markdown("### 🤖 AI Response")
            st.markdown(answer)
            save_learning("Study Assistant", question, answer)

elif menu == "Resume Helper":
    hero("📄 AI Resume Helper", "Enter your details and create a downloadable PDF resume.")
    st.caption("Fill only details that are true. You can leave optional fields blank.")
    with st.form("resume_form"):
        name = st.text_input("Full Name *")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        location = st.text_input("Location")
        summary = st.text_area("Professional Summary", height=90)
        skills = st.text_area("Technical Skills", placeholder="Python, SQL, Generative AI...")
        education = st.text_area("Education", placeholder="Degree, college, university, year, CGPA...")
        experience = st.text_area("Work Experience", placeholder="Role, organization, duration, responsibilities...")
        projects = st.text_area("Projects", placeholder="Project name, technologies, what you built...")
        languages = st.text_input("Languages")
        submitted = st.form_submit_button("Generate Resume PDF", use_container_width=True)
    if submitted:
        if not name.strip():
            st.error("Please enter your full name.")
        elif not any([email.strip(), phone.strip()]):
            st.error("Please enter at least an email address or phone number.")
        else:
            details = {
                "name": name, "email": email, "phone": phone, "location": location,
                "summary": summary, "skills": skills, "education": education,
                "experience": experience, "projects": projects, "languages": languages,
            }
            try:
                pdf_bytes = build_resume_pdf(details)
                st.success("Your resume PDF is ready.")
                st.download_button(
                    "⬇️ Download Resume",
                    data=pdf_bytes,
                    file_name=f"{name.strip().replace(' ', '_')}_Resume.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                )
            except Exception as exc:
                st.error(f"Could not create the PDF: {exc}")

elif menu == "Skill Assessment":
    hero("🎯 Python Skill Assessment", "Submit an answer or code snippet and receive structured feedback.")
    answer = st.text_area("Paste your Python answer or code here", height=190)
    if st.button("Evaluate My Answer", use_container_width=True):
        if not answer.strip():
            st.warning("Please write an answer or paste code first.")
        else:
            with st.spinner("Evaluating your answer..."):
                result = assess_python_skill(answer)
            st.markdown("### Assessment Feedback")
            st.markdown(result)

elif menu == "AI Interview":
    hero("🎤 AI Interview Practice", "Practice fresher-level interview questions and improve your answers.")
    role = st.text_input("Target role", placeholder="Example: Python Developer / AI Developer")
    if st.button("Generate Interview Question", use_container_width=True):
        if not role.strip():
            st.warning("Please enter a target role.")
        else:
            with st.spinner("Preparing a question..."):
                st.session_state["interview_question"] = generate_interview_question(role)
            st.session_state["interview_role"] = role
    question = st.session_state.get("interview_question")
    if question:
        st.markdown("### Your interview question")
        st.info(question)
        answer = st.text_area("Write your answer", height=160, key="interview_answer")
        if st.button("Evaluate My Answer", use_container_width=True):
            if not answer.strip():
                st.warning("Please write your answer first.")
            else:
                with st.spinner("Reviewing your answer..."):
                    feedback = evaluate_interview_answer(question, answer)
                st.markdown("### Feedback")
                st.markdown(feedback)

elif menu == "Student Dashboard":
    hero("📊 Student Dashboard", "A simple view of your saved learning activity.")
    history = get_learning_history()
    st.metric("Total saved learning sessions", len(history))
    if history:
        for row in reversed(history):
            with st.expander(f"{row[1]} — {row[4]}"):
                st.markdown("**Question**")
                st.write(row[2])
                st.markdown("**AI response**")
                st.write(row[3])
    else:
        st.info("No learning sessions saved yet. Ask a question in Study Assistant to get started.")
