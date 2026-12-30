
from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="IntelliDesk | AI Support Intelligence",
    page_icon="◈",
    layout="wide",
)

st.markdown(
    """
    <style>

    /* GLOBAL THEME */

    .stApp,
    .main {
        background: #090611;
        color: #F8FAFC;
    }

    .block-container {
        max-width: 1400px;
        padding-top: 1.4rem;
        padding-bottom: 3rem;
    }

    /* NAVIGATION */

    div.st-key-top-navigation {
        width: 100%;
        background: #120D20 !important;
        border: 1px solid #30213F;
        border-radius: 14px;
        padding: 1.05rem 0.2rem 0.15rem;
        margin-top: 0.65rem;
        margin-bottom: 0.7rem;
    }

    div.st-key-top-navigation a,
    div.st-key-top-navigation a * {
        color: #F8FAFC !important;
        fill: #F8FAFC !important;
    }

    div.st-key-top-navigation [data-testid="stPageLink-NavLink"] {
        width: 100% !important;
        min-height: 50px;
        box-sizing: border-box;
        border: 1px solid transparent;
        border-radius: 10px;
        padding: 0.72rem 0.55rem;
        justify-content: center;
        display: flex !important;
        align-items: center;
        text-decoration: none !important;
    }

    div.st-key-top-navigation [data-testid="stPageLink-NavLink"]:hover {
        background: rgba(168, 85, 247, 0.12) !important;
        border-color: #A855F7 !important;
    }

    div.st-key-top-navigation [aria-current="page"] {
        background: #6D28D9 !important;
        border-color: #A855F7 !important;
    }

    div.st-key-top-navigation [aria-current="page"],
    div.st-key-top-navigation [aria-current="page"] * {
        color: #FFFFFF !important;
    }

    /* SYSTEM STATUS SHORTCUT */

    div.st-key-top-system-status {
        position: fixed !important;
        top: 0.65rem !important;
        right: 0.65rem !important;
        width: 145px !important;
        min-height: 45px !important;
        z-index: 2147483647 !important;
    }

    div.st-key-top-system-status [data-testid="stPageLink-NavLink"] {
        color: #F8FAFC !important;
        background: #211536 !important;
        border: 1px solid #6D28D9 !important;
        width: 100% !important;
        min-height: 45px !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        border-radius: 10px !important;
        padding: 0.5rem !important;
        text-decoration: none !important;
    }

    div.st-key-top-system-status a,
    div.st-key-top-system-status a * {
        color: #F8FAFC !important;
        fill: #F8FAFC !important;
    }

    div.st-key-top-system-status [data-testid="stPageLink-NavLink"]:hover {
        background: #512580 !important;
        border-color: #C084FC !important;
    }

    /* BUTTONS */

    .stButton > button {
        border-radius: 10px !important;
        border: 1px solid #6D28D9 !important;
        background: #3B1B66 !important;
        color: #FFFFFF !important;
        font-weight: 650;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: #A855F7 !important;
        background: #512580 !important;
        color: #FFFFFF !important;
    }

    /* ALL TEXT INPUTS */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input,
    .stDateInput input,
    .stTimeInput input {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        border: 1px solid #A855F7 !important;
        border-radius: 9px !important;
        caret-color: #6D28D9 !important;
    }

    /* INPUT PLACEHOLDERS */

    .stTextInput input::placeholder,
    .stTextArea textarea::placeholder,
    .stNumberInput input::placeholder,
    .stDateInput input::placeholder,
    .stTimeInput input::placeholder {
        color: #6B7280 !important;
        -webkit-text-fill-color: #6B7280 !important;
        opacity: 1 !important;
    }

    /* BASEWEB INPUT FIX */

    div[data-baseweb="input"] {
        background-color: #FFFFFF !important;
        border-radius: 9px !important;
    }

    div[data-baseweb="input"] input {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #6D28D9 !important;
    }

    div[data-baseweb="textarea"] {
        background-color: #FFFFFF !important;
        border-radius: 9px !important;
    }

    div[data-baseweb="textarea"] textarea {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #6D28D9 !important;
    }

    /* CHAT INPUT */

    .stChatInput textarea {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #6D28D9 !important;
    }

    .stChatInput textarea::placeholder {
        color: #6B7280 !important;
        -webkit-text-fill-color: #6B7280 !important;
    }

    /* SELECT BOXES */

    .stSelectbox div[data-baseweb="select"] > div,
    .stMultiSelect div[data-baseweb="select"] > div {
        background: #171126 !important;
        border-color: #6D28D9 !important;
        color: #FFFFFF !important;
    }

    .stSelectbox div[data-baseweb="select"] span,
    .stMultiSelect div[data-baseweb="select"] span {
        color: #FFFFFF !important;
    }

    /* CHECKBOXES AND RADIO */

    .stCheckbox label,
    .stRadio label {
        color: #F8FAFC !important;
    }

    /* DIVIDERS */

    hr {
        border-color: #30213F !important;
    }

    /* SCROLLBAR */

    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }

    ::-webkit-scrollbar-track {
        background: #090611;
    }

    ::-webkit-scrollbar-thumb {
        background: #512580;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: #A855F7;
    }

    /* STREAMLIT CHROME */

    #MainMenu,
    footer {
        visibility: hidden;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------------------------
# INTELLIDESK BRAND
# -------------------------------------------------------------------

st.html("""
<style>
.intellidesk-header-brand {
    position: fixed;
    top: 0.72rem;
    left: 1rem;
    z-index: 1200;
    font-size: 1.35rem;
    font-weight: 850;
    letter-spacing: -0.045em;
    line-height: 1;
    pointer-events: none;
    user-select: none;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
}
</style>

<div class="intellidesk-header-brand">
    IntelliDesk
</div>
""")


# -------------------------------------------------------------------
# PAGE DEFINITIONS
# -------------------------------------------------------------------

home_page = st.Page(
    "pages/home.py",
    title="Home",
    icon=":material/home:",
    url_path="",
    default=True,
)

dashboard_page = st.Page(
    "pages/dashboard.py",
    title="Dashboard",
    icon=":material/dashboard:",
    url_path="dashboard",
)

analysis_page = st.Page(
    "pages/analysis.py",
    title="Analyze Feedback",
    icon=":material/analytics:",
    url_path="analyze",
)

search_page = st.Page(
    "pages/search.py",
    title="Search & Evidence",
    icon=":material/search:",
    url_path="search",
)

chatbot_page = st.Page(
    "pages/chatbot.py",
    title="AI Chatbot",
    icon=":material/chat:",
    url_path="chatbot",
)

evaluation_page = st.Page(
    "pages/evaluation.py",
    title="Evaluation",
    icon=":material/monitoring:",
    url_path="evaluation",
)

system_status_page = st.Page(
    "pages/system_status.py",
    title="System Status",
    icon=":material/settings:",
    url_path="system-status",
)


# -------------------------------------------------------------------
# TOP NAVIGATION
# -------------------------------------------------------------------

with st.container(key="top-navigation-shell"):

    with st.container(key="top-navigation"):

        nav_columns = st.columns(
            [1, 1, 1, 1, 1, 1],
            gap="small",
        )

        with nav_columns[0]:
            st.page_link(
                home_page,
                label="Home",
                icon=":material/home:",
                use_container_width=True,
            )

        with nav_columns[1]:
            st.page_link(
                dashboard_page,
                label="Dashboard",
                icon=":material/dashboard:",
                use_container_width=True,
            )

        with nav_columns[2]:
            st.page_link(
                analysis_page,
                label="Analyze Feedback",
                icon=":material/analytics:",
                use_container_width=True,
            )

        with nav_columns[3]:
            st.page_link(
                search_page,
                label="Search & Evidence",
                icon=":material/search:",
                use_container_width=True,
            )

        with nav_columns[4]:
            st.page_link(
                chatbot_page,
                label="AI Chatbot",
                icon=":material/chat:",
                use_container_width=True,
            )

        with nav_columns[5]:
            st.page_link(
                evaluation_page,
                label="Evaluation",
                icon=":material/monitoring:",
                use_container_width=True,
            )


# -------------------------------------------------------------------
# SYSTEM STATUS SHORTCUT
# -------------------------------------------------------------------

with st.container(key="top-system-status"):
    st.page_link(
        system_status_page,
        label="System Status",
        icon=":material/settings:",
        use_container_width=True,
    )


# -------------------------------------------------------------------
# APPLICATION NAVIGATION
# -------------------------------------------------------------------

page = st.navigation(
    [
        home_page,
        dashboard_page,
        analysis_page,
        search_page,
        chatbot_page,
        evaluation_page,
        system_status_page,
    ],
    position="hidden",
)


# -------------------------------------------------------------------
# RUN SELECTED PAGE
# -------------------------------------------------------------------

page.run()
