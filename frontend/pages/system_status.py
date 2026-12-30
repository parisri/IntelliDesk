
import streamlit as st

from services.api_client import APIClientError, api_client


# ============================================================
# IntelliDesk — Purple and Black Theme
# ============================================================

st.markdown(
    """
    <style>
    /* Main application */
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stAppViewContainer"] .main,
    [data-testid="stMainBlockContainer"],
    section.main,
    .main,
    .block-container {
        background: #090611 !important;
        color: #F5F3FF !important;
    }

    /* General text */
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] strong,
    [data-testid="stCaptionContainer"],
    h1, h2, h3, h4, h5, h6,
    p, label, small {
        color: #F5F3FF !important;
    }

    /* Inputs — white background and black text */
    [data-baseweb="input"],
    [data-baseweb="textarea"],
    [data-baseweb="select"] > div,
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stTextArea"] textarea {
        background: #FFFFFF !important;
        color: #111827 !important;
        border-color: #9333EA !important;
        -webkit-text-fill-color: #111827 !important;
    }

    /* Buttons */
    [data-testid="stBaseButton-primary"],
    [data-testid="stBaseButton-secondary"] {
        background: #7C3AED !important;
        color: #FFFFFF !important;
        border: 1px solid #9333EA !important;
        border-radius: 8px !important;
    }

    [data-testid="stBaseButton-primary"]:hover,
    [data-testid="stBaseButton-secondary"]:hover {
        background: #9333EA !important;
        border-color: #C084FC !important;
    }

    /* Containers */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #171025 !important;
        border: 1px solid #38234F !important;
        border-radius: 12px !important;
    }

    /* Expanders */
    [data-testid="stExpander"] {
        background: #171025 !important;
        border: 1px solid #493064 !important;
        border-radius: 10px !important;
    }

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] p,
    [data-testid="stExpander"] span {
        color: #F5F3FF !important;
    }

    /* Alerts */
    [data-testid="stAlert"] {
        background: #211536 !important;
        border: 1px solid #6D28D9 !important;
        color: #F5F3FF !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span {
        color: #F5F3FF !important;
    }

    /* Header */
    header[data-testid="stHeader"] {
        background: #090611 !important;
    }

    /* Divider */
    hr {
        border-color: #38234F !important;
    }

    /* Page heading */
    .status-header {
        padding: 0.5rem 0 1.25rem 0;
    }

    .status-eyebrow {
        color: #C084FC !important;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 0.5rem;
    }

    .status-title {
        color: #FFFFFF !important;
        font-size: 2.2rem;
        font-weight: 750;
        margin-bottom: 0.35rem;
    }

    .status-subtitle {
        color: #B9AFCB !important;
        font-size: 0.95rem;
        line-height: 1.6;
        margin-bottom: 1rem;
    }

    /* Service cards */
    .status-card {
        background: #171025;
        border: 1px solid #493064;
        border-radius: 12px;
        padding: 1rem;
        min-height: 115px;
    }

    .status-card-title {
        color: #B9AFCB !important;
        font-size: 0.82rem;
        margin-bottom: 0.55rem;
    }

    .status-ready {
        color: #4ADE80 !important;
        font-size: 1rem;
        font-weight: 650;
    }

    .status-error {
        color: #F87171 !important;
        font-size: 1rem;
        font-weight: 650;
    }

    .status-detail {
        color: #B9AFCB !important;
        font-size: 0.78rem;
        margin-top: 0.45rem;
    }

    /* Overall status */
    .overall-card {
        background: #171025;
        border: 1px solid #493064;
        border-radius: 12px;
        padding: 1.25rem;
        margin-bottom: 1.25rem;
    }

    .overall-title {
        color: #B9AFCB !important;
        font-size: 0.85rem;
        margin-bottom: 0.4rem;
    }

    .overall-status {
        color: #4ADE80 !important;
        font-size: 1.4rem;
        font-weight: 700;
    }

    .overall-status-error {
        color: #F87171 !important;
        font-size: 1.4rem;
        font-weight: 700;
    }

    /* Section headings */
    .section-title {
        color: #E9D5FF !important;
        font-size: 1.25rem;
        font-weight: 650;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Helpers
# ============================================================

def status_card(title, ready, detail):
    """Render a production-style service status card."""

    if ready:
        status_text = "● Ready"
        status_class = "status-ready"
    else:
        status_text = "● Unavailable"
        status_class = "status-error"

    st.markdown(
        f"""
        <div class="status-card">
            <div class="status-card-title">{title}</div>
            <div class="{status_class}">{status_text}</div>
            <div class="status-detail">{detail}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def check_endpoint(callable_endpoint):
    """
    Call a status endpoint and return:
        (success, response, error_message)
    """

    try:
        response = callable_endpoint()
        return True, response, None

    except APIClientError as exc:
        return False, None, str(exc)

    except Exception as exc:
        return False, None, str(exc)


# ============================================================
# Header
# ============================================================

st.markdown(
    """
    <div class="status-header">
        <div class="status-eyebrow">INTELLIDESK / SYSTEM MONITOR</div>
        <div class="status-title">System Status</div>
        <div class="status-subtitle">
            Monitor the availability of IntelliDesk application services.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Refresh
# ============================================================

refresh_col, _ = st.columns([1.6, 4.4])

with refresh_col:
    if st.button(
        "Refresh Status",
        icon=":material/refresh:",
        use_container_width=True,
    ):
        st.cache_data.clear()
        st.rerun()


# ============================================================
# Service Checks
# ============================================================

with st.spinner("Checking IntelliDesk services..."):

    health_ok, health_data, health_error = check_endpoint(
        api_client.get_health
    )

    analysis_ok, analysis_data, analysis_error = check_endpoint(
        api_client.get_analysis_status
    )

    upload_ok, upload_data, upload_error = check_endpoint(
        api_client.get_upload_status
    )

    search_ok, search_data, search_error = check_endpoint(
        api_client.get_search_status
    )

    analytics_endpoint = getattr(
        api_client,
        "get_analytics_status",
        None,
    )

    if callable(analytics_endpoint):
        analytics_ok, analytics_data, analytics_error = check_endpoint(
            analytics_endpoint
        )
    else:
        analytics_ok, analytics_data, analytics_error = (
            False,
            None,
            "Analytics status endpoint is unavailable.",
        )

    evaluation_ok, evaluation_data, evaluation_error = check_endpoint(
        api_client.get_evaluation_status
    )


all_services_ready = all(
    [
        health_ok,
        analysis_ok,
        upload_ok,
        search_ok,
        analytics_ok,
        evaluation_ok,
    ]
)


# ============================================================
# Overall Status
# ============================================================

if all_services_ready:
    st.markdown(
        """
        <div class="overall-card">
            <div class="overall-title">Overall System Status</div>
            <div class="overall-status">● Operational</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """
        <div class="overall-card">
            <div class="overall-title">Overall System Status</div>
            <div class="overall-status-error">
                ● Attention Required
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# Core API
# ============================================================

st.markdown(
    '<div class="section-title">Core API</div>',
    unsafe_allow_html=True,
)

api_col1, api_col2, api_col3 = st.columns(3)

with api_col1:
    status_card(
        "FastAPI",
        health_ok,
        (
            "Backend API is responding."
            if health_ok
            else "Backend API could not be reached."
        ),
    )

with api_col2:
    status_card(
        "Analysis Service",
        analysis_ok,
        (
            "Analysis route is ready."
            if analysis_ok
            else "Analysis route is unavailable."
        ),
    )

with api_col3:
    status_card(
        "PDF Upload",
        upload_ok,
        (
            "Upload route is ready."
            if upload_ok
            else "Upload route is unavailable."
        ),
    )


# ============================================================
# Application Services
# ============================================================

st.markdown(
    '<div class="section-title">Application Services</div>',
    unsafe_allow_html=True,
)

service_col1, service_col2, service_col3 = st.columns(3)

with service_col1:
    status_card(
        "Semantic Search",
        search_ok,
        (
            "Search route is ready."
            if search_ok
            else "Search route is unavailable."
        ),
    )

with service_col2:
    status_card(
        "Analytics",
        analytics_ok,
        (
            "Analytics route is ready."
            if analytics_ok
            else "Analytics route is unavailable."
        ),
    )

with service_col3:
    status_card(
        "Evaluation",
        evaluation_ok,
        (
            "Evaluation API is ready."
            if evaluation_ok
            else "Evaluation API is unavailable."
        ),
    )


# ============================================================
# Evaluation Availability
# ============================================================

st.markdown(
    '<div class="section-title">Evaluation Availability</div>',
    unsafe_allow_html=True,
)

if evaluation_ok and isinstance(evaluation_data, dict):

    supported_splits = evaluation_data.get(
        "supported_splits",
        [],
    )

    if supported_splits:
        split_col1, split_col2 = st.columns(2)

        development_available = (
            "development" in supported_splits
        )

        final_available = (
            "final_benchmark" in supported_splits
        )

        with split_col1:
            status_card(
                "Development Evaluation",
                development_available,
                (
                    "Evaluation report is supported."
                    if development_available
                    else "Development report is not available."
                ),
            )

        with split_col2:
            status_card(
                "Final Benchmark",
                final_available,
                (
                    "Benchmark evaluation is supported."
                    if final_available
                    else "Final benchmark is not available."
                ),
            )

    else:
        st.info(
            "The Evaluation API is available, but no supported "
            "evaluation splits were reported."
        )

else:
    st.info(
        "Evaluation availability could not be determined because "
        "the Evaluation API is unavailable."
    )


# ============================================================
# Diagnostic Details
# ============================================================

with st.expander(
    "Service Diagnostics",
    expanded=False,
):
    diagnostics = {
        "FastAPI": health_data if health_ok else health_error,
        "Analysis": analysis_data if analysis_ok else analysis_error,
        "Upload": upload_data if upload_ok else upload_error,
        "Search": search_data if search_ok else search_error,
        "Analytics": analytics_data if analytics_ok else analytics_error,
        "Evaluation": evaluation_data if evaluation_ok else evaluation_error,
    }

    st.json(diagnostics)
