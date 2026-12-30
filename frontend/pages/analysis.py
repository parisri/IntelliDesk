
from __future__ import annotations

import re
import html

import streamlit as st

from services.api_client import (
    APIClientError,
    api_client,
)


# ============================================================
# IntelliDesk Analysis Theme
# ============================================================

st.markdown(
    """
    <style>

    .page-eyebrow {
        color: #C084FC !important;
        font-size: 0.72rem;
        font-weight: 750;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }

    .page-title {
        color: #F5F3FF !important;
        font-size: 2.15rem;
        font-weight: 800;
        letter-spacing: -0.035em;
        margin-bottom: 0.4rem;
    }

    .page-description {
        color: #B9AFCB !important;
        font-size: 0.92rem;
        line-height: 1.7;
        margin-bottom: 1.5rem;
    }

    .section-title {
        color: #F5F3FF !important;
        font-size: 1.2rem;
        font-weight: 750;
        margin-top: 1.7rem;
        margin-bottom: 0.3rem;
    }

    .section-description {
        color: #A99BBE !important;
        font-size: 0.82rem;
        margin-bottom: 0.9rem;
    }

    .result-label {
        color: #B9AFCB !important;
        font-size: 0.76rem;
        font-weight: 650;
        margin-bottom: 0.5rem;
    }

    .result-value {
        color: #F5F3FF !important;
        font-size: 1.4rem;
        font-weight: 800;
        line-height: 1.3;
        word-break: break-word;
    }

    .category-value {
        color: #C084FC !important;
    }

    .confidence-value {
        color: #F5F3FF !important;
    }

    .metric-caption {
        color: #A99BBE !important;
        font-size: 0.72rem;
        margin-top: 0.5rem;
    }

    .explanation-box {
        background: linear-gradient(
            145deg,
            #1B1230,
            #120D20
        );
        border: 1px solid #553080;
        border-left: 4px solid #A855F7;
        border-radius: 13px;
        padding: 1.1rem;
        color: #E9DDFB !important;
        line-height: 1.75;
        overflow-wrap: anywhere;
    }

    .keyword {
        display: inline-block;
        background: #28163F;
        border: 1px solid #7041A0;
        border-radius: 999px;
        color: #E9D5FF !important;
        font-size: 0.78rem;
        padding: 0.42rem 0.8rem;
        margin: 0.2rem 0.25rem 0.2rem 0;
    }

    /* Content cards */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(
            145deg,
            #171025,
            #100B1B
        ) !important;
        border: 1px solid #35234D !important;
        border-radius: 14px !important;
    }

    /* Text and headings */
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    h1, h2, h3, h4, h5, h6,
    label {
        color: #F5F3FF !important;
    }

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {
        color: #A99BBE !important;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background: #151020 !important;
        border: 1px dashed #7041A0 !important;
        border-radius: 14px !important;
        padding: 0.8rem !important;
    }

    [data-testid="stFileUploader"] section {
        background: #1B1230 !important;
        border: 1px solid #553080 !important;
        border-radius: 10px !important;
    }

    [data-testid="stFileUploader"] button {
        background: #6D28D9 !important;
        color: #FFFFFF !important;
        border: 1px solid #A855F7 !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(
            135deg,
            #7C3AED,
            #9333EA
        ) !important;
        color: #FFFFFF !important;
        border: 1px solid #9333EA !important;
        border-radius: 9px !important;
        font-weight: 650 !important;
        padding: 0.55rem 1rem !important;
    }

    .stButton > button:hover {
        background: #6D28D9 !important;
        border-color: #C084FC !important;
    }

    /* Text area: dark text on white background */
    [data-testid="stTextArea"] textarea,
    [data-baseweb="textarea"] textarea {
        background: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        border: 1px solid #A78BFA !important;
        caret-color: #7C3AED !important;
    }

    /* Select boxes */
    [data-baseweb="select"] > div {
        background: #FFFFFF !important;
        border-color: #A78BFA !important;
    }

    [data-baseweb="select"] span {
        color: #111827 !important;
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"] {
        background: #FFFFFF !important;
    }

    [role="option"] {
        color: #111827 !important;
    }

    /* Progress bar */
    [data-testid="stProgress"] > div > div {
        background: #7C3AED !important;
    }

    /* Dataframe */
    [data-testid="stDataFrame"] {
        border: 1px solid #35234D !important;
        border-radius: 10px !important;
    }

    /* Expander */
    [data-testid="stExpander"] {
        background: #151020 !important;
        border: 1px solid #35234D !important;
        border-radius: 12px !important;
    }

    [data-testid="stExpander"] summary {
        color: #F5F3FF !important;
    }

    /* Dividers */
    hr {
        border-color: #35234D !important;
    }

    /* Main application background */
    .stApp,
    [data-testid="stAppViewContainer"],
    section.main {
        background: #090611 !important;
    }

    header[data-testid="stHeader"] {
        background: #090611 !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Helper functions
# ============================================================

def clean_flagged_keyword(keyword: object) -> str:
    """
    Remove trailing numeric rating values from flagged keywords.
    """

    text = str(keyword).strip()

    text = re.sub(
        r"\s*\d+\s*$",
        "",
        text,
    ).strip()

    return text


def render_result_card(
    label: str,
    value: str,
    caption: str,
    *,
    category: bool = False,
) -> None:

    with st.container(border=True):

        st.markdown(
            f'<div class="result-label">{html.escape(label)}</div>',
            unsafe_allow_html=True,
        )

        value_class = (
            "category-value"
            if category
            else "confidence-value"
        )

        st.markdown(
            f'<div class="result-value {value_class}">'
            f'{html.escape(str(value))}'
            f'</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            f'<div class="metric-caption">'
            f'{html.escape(caption)}'
            f'</div>',
            unsafe_allow_html=True,
        )


# ============================================================
# Page Header
# ============================================================

st.markdown(
    '<div class="page-eyebrow">INTELLIDESK AI WORKSPACE</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="page-title">Analyze Customer Feedback</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="page-description">
        Transform customer feedback into actionable insights.
        Upload PDF documents and let IntelliDesk extract, retrieve,
        classify and explain customer experiences using AI.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Upload Section
# ============================================================

st.markdown(
    '<div class="section-title">Upload Feedback</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-description">
        Upload one or multiple customer feedback PDFs for AI analysis.
    </div>
    """,
    unsafe_allow_html=True,
)

uploaded_files = st.file_uploader(
    "Choose PDF feedback forms",
    type=["pdf"],
    accept_multiple_files=True,
)


# ============================================================
# Multi-PDF Processing
# ============================================================

if uploaded_files:

    st.caption(
        f"{len(uploaded_files)} PDF"
        f"{'s' if len(uploaded_files) != 1 else ''} selected"
    )

    analyze_button = st.button(
        "Analyze Selected PDFs",
        type="primary",
        use_container_width=False,
    )

    if analyze_button:

        batch_results = []
        batch_errors = []

        progress_bar = st.progress(0)
        status_placeholder = st.empty()

        total_files = len(uploaded_files)

        for index, uploaded_file in enumerate(
            uploaded_files,
            start=1,
        ):

            status_placeholder.caption(
                f"Analyzing {index}/{total_files}: "
                f"{uploaded_file.name}"
            )

            file_bytes = uploaded_file.getvalue()

            # Validate current file

            if not file_bytes:

                batch_errors.append(
                    {
                        "filename": uploaded_file.name,
                        "error": "The selected PDF is empty.",
                    }
                )

                progress_bar.progress(
                    index / total_files
                )

                continue

            # Send PDF through existing API

            try:

                with st.spinner(
                    f"Processing {uploaded_file.name}..."
                ):

                    result = api_client.upload_pdf(
                        file_name=uploaded_file.name,
                        file_bytes=file_bytes,
                    )

                batch_results.append(result)

            except APIClientError as exc:

                batch_errors.append(
                    {
                        "filename": uploaded_file.name,
                        "error": str(exc),
                    }
                )

            except Exception as exc:

                batch_errors.append(
                    {
                        "filename": uploaded_file.name,
                        "error": (
                            f"Unexpected error: {str(exc)}"
                        ),
                    }
                )

            progress_bar.progress(
                index / total_files
            )

        status_placeholder.empty()

        # Store batch results

        st.session_state["batch_analyses"] = batch_results

        st.session_state["batch_analysis_errors"] = batch_errors

        st.session_state["latest_analysis"] = (
            batch_results[-1]
            if batch_results
            else None
        )

        # Batch feedback

        if batch_results:

            st.success(
                f"Successfully analyzed "
                f"{len(batch_results)} of "
                f"{total_files} PDF"
                f"{'s' if total_files != 1 else ''}."
            )

        if batch_errors:

            st.warning(
                f"{len(batch_errors)} PDF"
                f"{'s' if len(batch_errors) != 1 else ''} "
                f"could not be analyzed."
            )


# ============================================================
# Read Stored Batch Results
# ============================================================

batch_results = st.session_state.get(
    "batch_analyses",
    [],
)

batch_errors = st.session_state.get(
    "batch_analysis_errors",
    [],
)

if not batch_results:

    if batch_errors:

        st.error(
            "No PDF could be analyzed successfully."
        )

        for error in batch_errors:

            st.write(
                f"**{error['filename']}** — "
                f"{error['error']}"
            )

    else:

        st.info(
            "Upload one or more PDFs and select "
            "**Analyze Selected PDFs** to see the analysis."
        )

    st.stop()


# ============================================================
# Batch Summary
# ============================================================

if len(batch_results) > 1:

    st.markdown(
        '<div class="section-title">Batch Analysis Results</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-description">
            Summary of all successfully analyzed customer feedback PDFs.
        </div>
        """,
        unsafe_allow_html=True,
    )

    summary_rows = []

    for item in batch_results:

        confidence = item.get(
            "confidence",
            0.0,
        )

        summary_rows.append(
            {
                "File": item.get(
                    "filename",
                    "Unknown",
                ),
                "Category": item.get(
                    "category",
                    "Unknown",
                ),
                "Confidence": (
                    f"{confidence * 100:.1f}%"
                ),
                "Feedback ID": item.get(
                    "feedback_id",
                    "Unknown",
                ),
                "Retrieved": item.get(
                    "retrieved_count",
                    0,
                ),
            }
        )

    st.dataframe(
        summary_rows,
        use_container_width=True,
        hide_index=True,
    )

    if batch_errors:

        with st.expander(
            "View files that could not be analyzed"
        ):

            for error in batch_errors:

                st.write(
                    f"**{error['filename']}** — "
                    f"{error['error']}"
                )

    # Detailed result selector

    result_labels = []

    for index, item in enumerate(batch_results):

        result_labels.append(
            f"{index + 1}. "
            f"{item.get('filename', 'Unknown')} — "
            f"{item.get('category', 'Unknown')}"
        )

    selected_result = st.selectbox(
        "View detailed analysis",
        options=range(len(batch_results)),
        format_func=lambda index: result_labels[index],
    )

    result = batch_results[selected_result]

else:

    result = batch_results[0]


# ============================================================
# Extract Result Fields
# ============================================================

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

confidence = result.get(
    "confidence",
    0.0,
)

explanation = result.get(
    "explanation",
    "",
)

flagged_keywords = result.get(
    "flagged_keywords",
    [],
)

retrieved_count = result.get(
    "retrieved_count",
    0,
)

extracted_text = result.get(
    "extracted_text",
    "",
)


# ============================================================
# Analysis Result
# ============================================================

st.markdown(
    '<div class="section-title">Analysis Result</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-description">
        AI-generated classification based on the feedback and
        retrieved contextual evidence.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Result Cards
# ============================================================

result_columns = st.columns(4)

with result_columns[0]:

    render_result_card(
        label="Classification",
        value=category,
        caption="Customer experience category",
        category=True,
    )

with result_columns[1]:

    render_result_card(
        label="Confidence",
        value=f"{confidence * 100:.1f}%",
        caption="Model confidence",
    )

with result_columns[2]:

    render_result_card(
        label="Retrieved Evidence",
        value=str(retrieved_count),
        caption="Reference examples used",
    )

with result_columns[3]:

    render_result_card(
        label="Feedback ID",
        value=feedback_id,
        caption="Stored analysis record",
    )


# ============================================================
# Classification Rationale
# ============================================================

st.markdown(
    '<div class="section-title">Classification Rationale</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-description">
        Why IntelliDesk assigned this category.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="explanation-box">
        {html.escape(str(explanation))}
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Flagged Keywords
# ============================================================

st.markdown(
    '<div class="section-title">Flagged Keywords</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-description">
        Keywords identified by the classification pipeline as
        supporting evidence.
    </div>
    """,
    unsafe_allow_html=True,
)

cleaned_keywords = []

for keyword in flagged_keywords:

    cleaned_keyword = clean_flagged_keyword(
        keyword
    )

    if cleaned_keyword:
        cleaned_keywords.append(
            cleaned_keyword
        )

if cleaned_keywords:

    keyword_html = " ".join(
        f'<span class="keyword">'
        f'{html.escape(keyword)}'
        f'</span>'
        for keyword in cleaned_keywords
    )

    st.markdown(
        keyword_html,
        unsafe_allow_html=True,
    )

else:

    st.caption(
        "No flagged keywords were returned for this feedback."
    )


# ============================================================
# Extracted Feedback
# ============================================================

st.markdown(
    '<div class="section-title">Extracted Feedback</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-description">
        Text extracted from the uploaded PDF before AI analysis.
    </div>
    """,
    unsafe_allow_html=True,
)

if extracted_text:

    st.text_area(
        "Extracted text",
        value=extracted_text,
        height=300,
        label_visibility="collapsed",
    )

else:

    st.info(
        "No extracted text was returned by the backend."
    )


# ============================================================
# Analysis Metadata
# ============================================================

st.markdown(
    '<div class="section-title">Analysis Metadata</div>',
    unsafe_allow_html=True,
)

metadata_column1, metadata_column2 = st.columns(2)

with metadata_column1:

    with st.container(border=True):

        st.markdown(
            "**Source Document**"
        )

        st.write(filename)

with metadata_column2:

    with st.container(border=True):

        st.markdown(
            "**Processing Status**"
        )

        st.write(
            result.get(
                "status",
                "Unknown",
            )
        )

        st.caption(
            result.get(
                "message",
                "",
            )
        )
