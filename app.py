import streamlit as st
from utils import extract_resume_text
from analyzer import analyze_resume

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(to bottom, #0f172a, #020617);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 2px solid #FDBA74;
}

/* Hero Card */
.hero-card {
    border: 2px solid #FDBA74;
    border-radius: 20px;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    border: 2px solid #FDBA74;
    border-radius: 15px;
    padding: 10px;
}

/* Text Input */
.stTextInput input {
    border: 2px solid #FDBA74;
    border-radius: 12px;
}

/* Analyze Button */
div.stButton > button {
    width: 100%;
    height: 60px;
    border-radius: 15px;
    border: none;
    font-size: 20px;
    font-weight: bold;

    background: linear-gradient(
        90deg,
        #FDBA74,
        #FB923C
    );

    color: black;
}

div.stButton > button:hover {
    transform: scale(1.03);
    transition: 0.3s;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: #1E293B;
    border: 2px solid #FDBA74;
    border-radius: 15px;
    padding: 15px;
}

/* Tabs */
button[data-baseweb="tab"] {
    background-color: #1E293B;
    border-radius: 10px;
    color: white;
}

button[data-baseweb="tab"][aria-selected="true"] {
    border-bottom: 3px solid #FDBA74;
}

/* Horizontal Line */
hr {
    border: 1px solid #FDBA74;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Resumes Analyzed", "100+")

with col2:
    st.metric("Interview Categories", "22")

with col3:
    st.metric("Questions Generated", "220+")

with col4:
    st.metric("AI Model", "Easy Analysis")

st.markdown("""
<div class="hero-card"
style="
background: linear-gradient(135deg,#1E293B,#0F172A);
padding:40px;
text-align:center;
margin-bottom:20px;
box-shadow: 0px 0px 20px rgba(253,186,116,0.3);
">

<h1 style="color:white;">
🚀 AI Resume Analyzer
</h1>

<h3 style="color:#FDBA74;">
AI-Powered Resume Screening & Interview Preparation
</h3>

<p style="color:#E5E7EB;font-size:18px;">
Upload your resume and get AI-generated interview questions,
career insights, ATS evaluation, and skill analysis.
</p>

</div>
""", unsafe_allow_html=True)

# ---------------- FEATURE CARDS ----------------

card1, card2, card3 = st.columns(3)

with card1:
    st.success("📄 Resume Analysis")

with card2:
    st.info("🎤 Interview Questions")

with card3:
    st.warning("📊 ATS Evaluation")

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- INPUT SECTION ----------------

col1, col2 = st.columns([2, 1])

with col1:
    uploaded_file = st.file_uploader(
        "📄 Upload Resume",
        type=["pdf"]
    )

with col2:
    job_role = st.text_input(
        "🎯 Target Job Role",
        placeholder="Data Analyst"
    )

st.markdown("---")

# ---------------- ANALYSIS ----------------

if uploaded_file:

    st.success("✅ Resume uploaded successfully!")

    resume_text = extract_resume_text(uploaded_file)

    center1, center2, center3 = st.columns([1, 2, 1])

    with center2:
        analyze_btn = st.button(
            "🚀 Analyze Resume",
            use_container_width=True
        )

    if analyze_btn:

        with st.spinner("🔍 Analyzing Resume..."):

            result = analyze_resume(
                resume_text,
                job_role
            )

        st.markdown("---")

        # ATS SCORE CARD (Demo Value)

        st.subheader("📊 ATS Score")

        ats_score = 85

        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric("ATS Score", f"{ats_score}/100")

        with metric2:
            st.metric("Target Role", job_role)

        with metric3:
            st.metric("Resume Status", "Strong")

        st.progress(ats_score / 100)

        st.markdown("---")

                # ---------------- TABS ----------------

        tab1, tab2, tab3 = st.tabs(
            [
                "📄 Analysis",
                "📊 ATS Score",
                "📑 Resume Text"
            ]
        )

        with tab1:

            st.subheader("Analysis Result")

            st.write(result)

        with tab2:

            st.subheader("ATS Evaluation")

            st.metric(
                "Current Score",
                f"{ats_score}/100"
            )

            st.progress(
                ats_score / 100
            )

        with tab3:

            st.subheader("Extracted Resume")

            st.text_area(
                "Resume Content",
                resume_text,
                height=400
            )

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <center style='color:#FDBA74'>
    Developed By Koushik Mangalagiri
    </center>
    """,
    unsafe_allow_html=True
)