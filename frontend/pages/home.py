
from __future__ import annotations

from pathlib import Path
import base64

import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="IntelliDesk | AI Support Intelligence",
    page_icon="◈",
    layout="wide",
)


# ============================================================
# HERO IMAGE
# ============================================================

HERO_IMAGE_PATH = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "Hero.png"
)

try:
    hero_bytes = HERO_IMAGE_PATH.read_bytes()
    hero_b64 = base64.b64encode(hero_bytes).decode("utf-8")
    HERO_IMAGE_DATA_URI = f"data:image/png;base64,{hero_b64}"
except (FileNotFoundError, OSError):
    HERO_IMAGE_DATA_URI = ""


# ============================================================
# INTELLIDESK PURPLE THEME
# ============================================================

st.html("""
<style>

/* GLOBAL PAGE */

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
section.main,
[data-testid="stMainBlockContainer"] {
    background: #090611 !important;
    color: #F8FAFC !important;
}

[data-testid="stHeader"] {
    background: #090611 !important;
}

.block-container {
    max-width: 1350px;
    padding-top: 1.8rem;
    padding-bottom: 3rem;
}

/* TYPOGRAPHY */

h1, h2, h3, h4, h5, h6 {
    color: #F8FAFC !important;
    letter-spacing: -0.035em;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stCaptionContainer"] {
    color: #C4B5D9 !important;
    line-height: 1.7;
}

/* BRAND */

.intellidesk-brand {
    color: #FFFFFF !important;
    font-size: 1.2rem;
    font-weight: 850;
    letter-spacing: -0.04em;
}

/* HERO SECTION */

.intellidesk-hero {
    position: relative;
    min-height: 460px;
    overflow: hidden;
    border-radius: 22px;
    margin: 1rem 0 2.8rem 0;
    background:
        radial-gradient(
            circle at 85% 20%,
            rgba(168, 85, 247, 0.35),
            transparent 35%
        ),
        linear-gradient(
            120deg,
            #10091D 0%,
            #21103D 55%,
            #3B1B66 100%
        );
    border: 1px solid #512580;
    box-shadow: 0 18px 55px rgba(0, 0, 0, 0.35);
}

.intellidesk-hero-image {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center;
    opacity: 0.30;
}

.intellidesk-hero-overlay {
    position: absolute;
    inset: 0;
    background: linear-gradient(
        90deg,
        rgba(9, 6, 17, 0.97) 0%,
        rgba(22, 12, 40, 0.91) 55%,
        rgba(40, 18, 68, 0.45) 100%
    );
}

.intellidesk-hero-content {
    position: relative;
    z-index: 2;
    padding: clamp(2rem, 5vw, 4.5rem);
    max-width: 900px;
}

.intellidesk-eyebrow {
    display: inline-block;
    color: #D8B4FE;
    background: rgba(168, 85, 247, 0.13);
    border: 1px solid rgba(192, 132, 252, 0.35);
    border-radius: 30px;
    padding: 0.55rem 0.9rem;
    font-size: 0.74rem;
    font-weight: 800;
    letter-spacing: 0.13em;
    margin-bottom: 1.5rem;
}

.intellidesk-hero h1 {
    color: #FFFFFF !important;
    font-size: clamp(2.4rem, 5vw, 4.3rem);
    font-weight: 850;
    line-height: 1.12;
    letter-spacing: -0.055em;
    margin-bottom: 1.2rem;
}

.intellidesk-hero h1 span {
    color: #C084FC;
}

.intellidesk-hero p {
    color: #E9DDF7 !important;
    font-size: 1.05rem;
    line-height: 1.85;
    max-width: 680px;
}

/* SECTION LABELS */

.section-kicker {
    display: inline-block;
    color: #D8B4FE;
    background: rgba(168, 85, 247, 0.10);
    border: 1px solid rgba(168, 85, 247, 0.30);
    border-radius: 30px;
    padding: 0.42rem 0.85rem;
    margin: 0.5rem 0 0.8rem 0;
    font-size: 0.70rem;
    font-weight: 850;
    letter-spacing: 0.13em;
}

/* INTRODUCTION */

.intro-text {
    color: #C4B5D9 !important;
    font-size: 1.04rem;
    line-height: 1.85;
    max-width: 950px;
}

/* FEATURE CARDS */

div[class*="st-key-home-card-"] {
    background: linear-gradient(
        145deg,
        #171025,
        #110B1D
    ) !important;
    border: 1px solid #30213F !important;
    border-radius: 15px !important;
    padding: 0.75rem !important;
    min-height: 195px;
    box-shadow: 0 7px 22px rgba(0, 0, 0, 0.20);
    transition: transform 0.2s ease,
                border-color 0.2s ease,
                box-shadow 0.2s ease;
}

div[class*="st-key-home-card-"]:hover {
    transform: translateY(-4px);
    border-color: #A855F7 !important;
    box-shadow: 0 12px 30px rgba(124, 58, 237, 0.16);
}

div[class*="st-key-home-card-"] h3,
div[class*="st-key-home-card-"] h4 {
    color: #FFFFFF !important;
    font-size: 1.05rem;
}

div[class*="st-key-home-card-"] p {
    color: #C4B5D9 !important;
    font-size: 0.91rem;
    line-height: 1.65;
}

div[class*="st-key-home-card-"] [data-testid="stCaptionContainer"] {
    color: #C084FC !important;
    font-weight: 800;
    letter-spacing: 0.08em;
}

/* ARCHITECTURE CARDS */

div[class*="st-key-home-card-architecture-"] {
    min-height: 145px;
    border-left: 3px solid #9333EA !important;
}

/* ROADMAP CARDS */

div[class*="st-key-home-card-roadmap-"] {
    min-height: 170px;
}

/* TECHNOLOGY PILLS */

[data-testid="stMarkdownContainer"] code {
    display: inline-block;
    background: #211334 !important;
    border: 1px solid #512580 !important;
    color: #D8B4FE !important;
    border-radius: 7px;
    padding: 0.35rem 0.65rem;
    font-weight: 650;
}

/* BUTTONS */

.stButton > button {
    border-radius: 9px;
    border: 1px solid #6D28D9;
    background: #3B1B66;
    color: #FFFFFF !important;
    font-weight: 650;
}

.stButton > button:hover {
    background: #512580;
    border-color: #A855F7;
}

/* PAGE LINKS */

div[data-testid="stPageLink-NavLink"] a {
    color: #F8FAFC !important;
}

div[data-testid="stPageLink-NavLink"] a:hover {
    background: rgba(168, 85, 247, 0.12) !important;
    border-color: #A855F7 !important;
}

/* DIVIDERS */

hr {
    border-color: #30213F !important;
    margin: 2rem 0;
}

/* FOOTER */

.intellidesk-footer {
    text-align: center;
    padding: 2rem 0 1rem;
    border-top: 1px solid #30213F;
}

.intellidesk-footer-brand {
    color: #FFFFFF;
    font-size: 1.4rem;
    font-weight: 850;
    letter-spacing: -0.04em;
}

.intellidesk-footer-tagline {
    color: #A78BBA;
    font-size: 0.85rem;
    margin-top: 0.5rem;
}

/* CLEANUP */

#MainMenu,
footer {
    visibility: hidden;
}

/* RESPONSIVE */

@media (max-width: 768px) {
    .intellidesk-hero {
        min-height: 390px;
    }

    .intellidesk-hero-content {
        padding: 2rem 1.5rem;
    }

    .intellidesk-hero h1 {
        font-size: 2.5rem;
    }
}

</style>
""")


# ============================================================
# HERO SECTION
# ============================================================

hero_image_html = (
    f'<img class="intellidesk-hero-image" '
    f'src="{HERO_IMAGE_DATA_URI}" '
    f'alt="IntelliDesk technology background">'
    if HERO_IMAGE_DATA_URI
    else ""
)

st.html(f"""
<section class="intellidesk-hero">

    {hero_image_html}

    <div class="intellidesk-hero-overlay"></div>

    <div class="intellidesk-hero-content">

        <div class="intellidesk-eyebrow">
            AI-POWERED CUSTOMER SUPPORT INTELLIGENCE
        </div>

        <h1>
            Make every customer
            <span>conversation count.</span>
        </h1>

        <p>
            IntelliDesk transforms customer feedback into structured,
            explainable intelligence through document processing,
            AI-powered classification, semantic retrieval and analytics.
        </p>

    </div>

</section>
""")


# ============================================================
# INTRODUCTION
# ============================================================

st.html('<div class="section-kicker">THE CHALLENGE</div>')

st.header("Customer feedback deserves more than manual review")

st.markdown(
    """
    <div class="intro-text">
    Support teams receive valuable information through feedback forms
    and customer documents. However, manually reviewing large volumes
    of information makes it difficult to identify recurring issues,
    understand customer sentiment and respond consistently.
    </div>
    """,
    unsafe_allow_html=True,
)

st.write(
    "IntelliDesk aims to make that information easier to understand "
    "and act upon."
)

st.divider()


# ============================================================
# PROBLEMS
# ============================================================

st.html('<div class="section-kicker">WHY INTELLIDESK</div>')

st.header("Turning scattered feedback into useful insight")

problems = [
    (
        "01",
        "Growing document volumes",
        "Customer feedback documents accumulate quickly and become "
        "difficult to review individually.",
    ),
    (
        "02",
        "Time-consuming analysis",
        "Manual review takes time and can lead to inconsistent "
        "interpretation of customer experiences.",
    ),
    (
        "03",
        "Hidden customer signals",
        "Complaints, recurring problems and positive feedback can "
        "remain buried inside lengthy documents.",
    ),
    (
        "04",
        "Limited visibility",
        "Without structured analysis, identifying patterns across "
        "multiple customer responses becomes difficult.",
    ),
]

columns = st.columns(4)

for column, (number, title, description) in zip(columns, problems):
    with column:
        with st.container(
            border=True,
            key=f"home-card-problem-{number}",
        ):
            st.caption(number)
            st.markdown(f"### {title}")
            st.write(description)

st.divider()


# ============================================================
# PLATFORM CAPABILITIES
# ============================================================

st.html('<div class="section-kicker">PLATFORM CAPABILITIES</div>')

st.header("From customer documents to structured intelligence")

st.write(
    "The current IntelliDesk foundation combines document processing, "
    "retrieval-augmented generation and AI classification to produce "
    "structured customer feedback insights."
)

features = [
    (
        "01",
        "Document Intelligence",
        "Extract and process customer feedback from PDF documents "
        "before sending the information through the analysis pipeline.",
    ),
    (
        "02",
        "RAG-Powered Retrieval",
        "Retrieve semantically relevant historical feedback to provide "
        "additional context during analysis.",
    ),
    (
        "03",
        "Explainable Classification",
        "Generate a customer experience category, confidence score, "
        "reasoning and relevant flagged keywords.",
    ),
    (
        "04",
        "Analytics & Evaluation",
        "Explore customer feedback patterns and evaluate model "
        "performance using benchmark data.",
    ),
]

columns = st.columns(4)

for column, (number, title, description) in zip(columns, features):
    with column:
        with st.container(
            border=True,
            key=f"home-card-feature-{number}",
        ):
            st.caption(number)
            st.markdown(f"### {title}")
            st.write(description)

st.divider()


# ============================================================
# CLASSIFICATION CATEGORIES
# ============================================================

st.html('<div class="section-kicker">AI CLASSIFICATION</div>')

st.header("Understanding four levels of customer experience")

st.write(
    "The classification system evaluates the overall customer "
    "experience using the available feedback and contextual evidence."
)

categories = [
    (
        "Excellent",
        "Strong satisfaction, positive experiences and customer advocacy.",
    ),
    (
        "Good",
        "Generally positive experiences with minor reservations.",
    ),
    (
        "Need Improvements",
        "Specific service gaps and opportunities for improvement.",
    ),
    (
        "Poor",
        "Significant dissatisfaction or serious negative experiences.",
    ),
]

columns = st.columns(4)

for column, (title, description) in zip(columns, categories):
    key = title.lower().replace(" ", "-")

    with column:
        with st.container(
            border=True,
            key=f"home-card-category-{key}",
        ):
            st.markdown(f"### {title}")
            st.write(description)

st.divider()


# ============================================================
# WORKFLOW
# ============================================================

st.html('<div class="section-kicker">WORKFLOW</div>')

st.header("How IntelliDesk works")

st.write(
    "The current processing pipeline combines document extraction, "
    "semantic retrieval and structured AI classification."
)

workflow = [
    (
        "01",
        "Upload",
        "Customer feedback documents are submitted for processing.",
    ),
    (
        "02",
        "Extract",
        "Document text is extracted and prepared for analysis.",
    ),
    (
        "03",
        "Retrieve",
        "Relevant contextual information is retrieved from the vector store.",
    ),
    (
        "04",
        "Analyze",
        "The AI classification pipeline evaluates the customer feedback.",
    ),
    (
        "05",
        "Understand",
        "Structured results and supporting explanations are presented.",
    ),
]

columns = st.columns(5)

for column, (number, title, description) in zip(columns, workflow):
    with column:
        with st.container(
            border=True,
            key=f"home-card-workflow-{number}",
        ):
            st.caption(number)
            st.markdown(f"### {title}")
            st.write(description)

st.divider()


# ============================================================
# SYSTEM ARCHITECTURE
# ============================================================

st.html('<div class="section-kicker">SYSTEM ARCHITECTURE</div>')

st.header("A modular AI application")

st.write(
    "IntelliDesk separates the user interface, application APIs, "
    "AI orchestration and data storage into distinct layers."
)

architecture = [
    (
        "01",
        "Streamlit — Frontend",
        "User interface, dashboards, document analysis and navigation.",
    ),
    (
        "02",
        "FastAPI — Backend",
        "Application endpoints, document uploads, processing and APIs.",
    ),
    (
        "03",
        "LangChain — AI Orchestration",
        "Retrieval, prompt management and contextual AI workflows.",
    ),
    (
        "04",
        "AI & Data Layer",
        "Gemini, Sentence Transformers, FAISS and database persistence.",
    ),
]

for number, title, description in architecture:
    with st.container(
        border=True,
        key=f"home-card-architecture-{number}",
    ):
        st.caption(f"LAYER {number}")
        st.markdown(f"### {title}")
        st.write(description)


# ============================================================
# TECHNOLOGY STACK
# ============================================================

st.divider()

st.html('<div class="section-kicker">TECHNOLOGY STACK</div>')

st.header("Built with modern development tools")

st.write(
    "The project combines Python-based application development, "
    "AI orchestration, vector search and structured data processing."
)

technologies = [
    "Python",
    "Streamlit",
    "FastAPI",
    "LangChain",
    "Google Gemini",
    "Sentence Transformers",
    "FAISS",
    "PostgreSQL",
    "PyMuPDF",
    "RAG",
]

for row in (technologies[:5], technologies[5:]):
    columns = st.columns(len(row))

    for column, technology in zip(columns, row):
        with column:
            st.markdown(f"`{technology}`")


# ============================================================
# FUTURE DEVELOPMENT
# ============================================================

st.divider()

st.html('<div class="section-kicker">ROADMAP</div>')

st.header("Where IntelliDesk is heading")

st.write(
    "The next development phase will extend the existing feedback "
    "intelligence foundation into a broader customer-support platform."
)

roadmap = [
    (
        "Ticket Intelligence",
        "Extend the analysis pipeline to classify support tickets "
        "and identify their urgency.",
    ),
    (
        "Knowledge Assistant",
        "Develop a retrieval-based assistant that can answer support "
        "questions using an approved knowledge base.",
    ),
    (
        "Support Analytics",
        "Build deeper visibility into ticket trends, recurring issues "
        "and customer-support performance.",
    ),
]

columns = st.columns(3)

for index, (title, description) in enumerate(roadmap, start=1):
    with columns[index - 1]:
        with st.container(
            border=True,
            key=f"home-card-roadmap-{index}",
        ):
            st.markdown(f"### {title}")
            st.write(description)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.html("""
<div class="intellidesk-footer">

    <div class="intellidesk-footer-brand">
        IntelliDesk
    </div>

    <div class="intellidesk-footer-tagline">
        AI-Powered Customer Support Intelligence
    </div>

</div>
""")
