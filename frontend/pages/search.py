
import html
import json

import streamlit as st

from services.api_client import APIClientError, api_client


st.set_page_config(
    page_title="Search & Evidence | IntelliDesk",
    page_icon="🔎",
    layout="wide",
)


# ============================================================
# PAGE STYLING
# ============================================================

st.markdown(
    """
    <style>
    /* GLOBAL BACKGROUND */

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMainBlockContainer"],
    section.main,
    .main {
        background: #090611 !important;
        color: #F5F3FF !important;
    }

    .block-container {
        max-width: 1400px;
        padding-top: 1.4rem;
        padding-bottom: 3rem;
    }

    /* GENERAL TEXT */

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] strong,
    [data-testid="stCaptionContainer"],
    h1, h2, h3, h4, h5, h6,
    label {
        color: #F5F3FF !important;
    }

    /* ========================================================
       TEXT INPUT AND TEXT AREA
       Explicitly target actual editable controls.
       ======================================================== */

    div[data-testid="stTextArea"] textarea,
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input,
    div[data-baseweb="textarea"] textarea,
    div[data-baseweb="input"] input {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #7C3AED !important;
        border: 1px solid #9333EA !important;
        border-radius: 9px !important;
        opacity: 1 !important;
    }

    div[data-testid="stTextArea"] textarea:focus,
    div[data-testid="stTextInput"] input:focus,
    div[data-baseweb="textarea"] textarea:focus,
    div[data-baseweb="input"] input:focus {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        border-color: #A855F7 !important;
        box-shadow: 0 0 0 1px #A855F7 !important;
    }

    div[data-testid="stTextArea"] textarea::placeholder,
    div[data-testid="stTextInput"] input::placeholder,
    div[data-baseweb="textarea"] textarea::placeholder,
    div[data-baseweb="input"] input::placeholder {
        color: #6B7280 !important;
        -webkit-text-fill-color: #6B7280 !important;
        opacity: 1 !important;
    }

    /* Input wrappers */

    div[data-baseweb="input"],
    div[data-baseweb="textarea"] {
        background: #FFFFFF !important;
        border-radius: 9px !important;
    }

    /* Remove conflicting inherited text styles from input wrappers.
       Do not force every nested span to black. */

    div[data-baseweb="input"] input,
    div[data-baseweb="textarea"] textarea {
        font-size: 15px !important;
        font-weight: 450 !important;
    }

    /* ========================================================
       SELECT BOXES
       ======================================================== */

    div[data-baseweb="select"] > div {
        background: #171126 !important;
        border-color: #9333EA !important;
        color: #FFFFFF !important;
    }

    div[data-baseweb="select"] input {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    div[data-baseweb="select"] span {
        color: #FFFFFF !important;
    }

    [role="listbox"],
    [role="option"] {
        background: #FFFFFF !important;
        color: #111827 !important;
    }

    /* ========================================================
       SLIDER
       ======================================================== */

    [data-testid="stSlider"] label,
    [data-testid="stSlider"] p {
        color: #F5F3FF !important;
    }

    [data-testid="stSlider"] [data-testid="stTickBarMin"],
    [data-testid="stSlider"] [data-testid="stTickBarMax"] {
        color: #C4B5FD !important;
    }

    /* ========================================================
       CARDS AND CONTAINERS
       ======================================================== */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #171025 !important;
        border: 1px solid #38234F !important;
        border-radius: 12px !important;
    }

    [data-testid="stExpander"] {
        background: #171025 !important;
        border: 1px solid #38234F !important;
        border-radius: 10px !important;
    }

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p,
    [data-testid="stExpander"] summary span {
        color: #F5F3FF !important;
    }

    /* ========================================================
       BUTTONS
       ======================================================== */

    [data-testid="stBaseButton-primary"] {
        background: #7C3AED !important;
        color: #FFFFFF !important;
        border: 1px solid #9333EA !important;
        border-radius: 8px !important;
        font-weight: 650 !important;
    }

    [data-testid="stBaseButton-primary"]:hover {
        background: #9333EA !important;
        border-color: #C084FC !important;
    }

    [data-testid="stBaseButton-secondary"] {
        background: #241638 !important;
        color: #FFFFFF !important;
        border: 1px solid #7C3AED !important;
    }

    /* ========================================================
       ALERTS
       ======================================================== */

    [data-testid="stAlert"] {
        background: #211536 !important;
        border: 1px solid #6D28D9 !important;
        color: #F5F3FF !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span {
        color: #F5F3FF !important;
    }

    /* ========================================================
       JSON AND CODE
       ======================================================== */

    [data-testid="stJson"] {
        background: #110B1C !important;
        border: 1px solid #38234F !important;
        border-radius: 8px !important;
        padding: 10px !important;
        color: #E9D5FF !important;
    }

    code {
        color: #D8B4FE !important;
        background: #211536 !important;
    }

    /* ========================================================
       HEADER
       ======================================================== */

    header[data-testid="stHeader"] {
        background: #090611 !important;
    }

    hr {
        border-color: #38234F !important;
    }

    /* ========================================================
       PAGE HEADER
       ======================================================== */

    .search-header {
        margin-bottom: 1.5rem;
    }

    .search-eyebrow {
        color: #C084FC !important;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }

    .search-title {
        color: #FFFFFF !important;
        font-size: 2.2rem;
        font-weight: 750;
        margin-bottom: 0.35rem;
    }

    .search-subtitle {
        color: #B9AFCB !important;
        font-size: 1rem;
        line-height: 1.6;
        margin-bottom: 1.5rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="search-header">
        <div class="search-eyebrow">INTELLIDESK / KNOWLEDGE BASE</div>
        <div class="search-title">Search & Evidence</div>
        <div class="search-subtitle">
            Find semantically similar customer feedback and inspect
            the evidence retrieved from your feedback knowledge base.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SEARCH CONTROLS
# ============================================================

with st.container(border=True):

    st.markdown("### Semantic Search")

    query = st.text_area(
        "Search query",
        placeholder=(
            "Example: Customers complaining about slow service "
            "and unresolved issues"
        ),
        height=100,
        key="semantic_search_query",
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        result_count = st.slider(
            "Number of results",
            min_value=1,
            max_value=10,
            value=5,
            key="semantic_search_result_count",
        )

    with col2:
        search_button = st.button(
            "🔎 Search Feedback",
            type="primary",
            use_container_width=True,
        )


# ============================================================
# SEARCH EXECUTION
# ============================================================

if search_button:

    if not query.strip():
        st.warning("Enter a search query before searching.")
        st.stop()

    with st.spinner("Searching customer feedback..."):

        try:
            response = api_client.search_feedback(
                query=query.strip(),
                k=result_count,
            )

            st.session_state["search_results"] = response
            st.session_state["search_query"] = query.strip()

        except APIClientError as exc:
            st.error(f"Search failed: {exc}")
            st.stop()


# ============================================================
# RESULTS
# ============================================================

response = st.session_state.get("search_results")

if response:

    results = response.get("results", [])

    st.markdown("---")
    st.markdown("### Search Results")

    searched_query = st.session_state.get("search_query", "")

    if searched_query:
        st.caption(f'Query: "{searched_query}"')

    if not results:
        st.info("No matching feedback was found.")
        st.stop()

    st.success(
        f"Found {len(results)} relevant result(s)."
    )

    for index, result in enumerate(results, start=1):

        filename = result.get(
            "filename",
            "Unknown file",
        )

        feedback_id = result.get(
            "feedback_id",
            "Unknown",
        )

        category = result.get(
            "category",
            "Unknown",
        )

        similarity = result.get("similarity")

        content = (
            result.get("content")
            or result.get("feedback", "")
        )

        # ----------------------------------------------------
        # Similarity formatting
        # ----------------------------------------------------

        if similarity is not None:

            try:
                similarity_value = float(similarity)
                similarity_text = f"{similarity_value:.3f}"

            except (TypeError, ValueError):
                similarity_text = str(similarity)

        else:
            similarity_text = "N/A"

        # ----------------------------------------------------
        # Result card
        # ----------------------------------------------------

        with st.container(border=True):

            col1, col2, col3 = st.columns(
                [3, 1.5, 1.5]
            )

            with col1:

                st.markdown(
                    f"**{index}. "
                    f"{html.escape(str(filename))}**"
                )

                st.caption(
                    f"Feedback ID: {feedback_id}"
                )

            with col2:

                with st.container(border=True):

                    st.caption("Similarity")
                    st.write(similarity_text)

            with col3:

                with st.container(border=True):

                    st.caption("Category")
                    st.write(category)

            # ------------------------------------------------
            # Retrieved evidence
            # ------------------------------------------------

            st.markdown("**Retrieved Evidence**")

            if content:

                with st.container(border=True):

                    evidence_lines = [
                        line.strip()
                        for line in str(content).splitlines()
                        if line.strip()
                    ]

                    for line in evidence_lines or [
                        str(content).strip()
                    ]:
                        st.write(line)

            else:

                st.caption(
                    "No evidence text returned by the API."
                )

            # ------------------------------------------------
            # Retrieval details
            # ------------------------------------------------

            with st.expander("View retrieval details"):

                detail_col1, detail_col2 = st.columns(2)

                with detail_col1:

                    st.markdown(
                        f"""
                        **Source file**

                        `{filename}`

                        **Feedback ID**

                        `{feedback_id}`
                        """
                    )

                with detail_col2:

                    st.markdown(
                        f"""
                        **Category**

                        `{category}`

                        **Similarity** (higher is more similar)

                        `{similarity_text}`
                        """
                    )

                st.markdown("**Raw API result**")

                st.json(result)

else:

    # ========================================================
    # EMPTY STATE
    # ========================================================

    with st.container(border=True):

        st.markdown("### Explore your feedback corpus")

        st.caption(
            "Enter a natural-language query to retrieve semantically "
            "similar customer feedback from the reference knowledge base."
        )

        st.info(
            "Search uses semantic retrieval rather than simple keyword "
            "matching. Results are retrieved from the FAISS-backed "
            "feedback corpus."
        )
