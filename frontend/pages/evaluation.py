
import streamlit as st
import pandas as pd

from concurrent.futures import ThreadPoolExecutor

from services.api_client import APIClientError, api_client


# ============================================================
# IntelliDesk — Purple and Black Theme
# ============================================================

st.markdown(
    """
    <style>
    /* Main application background */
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

    /* Inputs — white background, black text */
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

    [data-testid="stTextInput"] input::placeholder,
    [data-testid="stTextArea"] textarea::placeholder {
        color: #6B7280 !important;
        -webkit-text-fill-color: #6B7280 !important;
    }

    [data-baseweb="input"] *,
    [data-baseweb="textarea"] *,
    [data-baseweb="select"] * {
        color: #111827 !important;
    }

    /* Dropdown */
    [role="listbox"],
    [role="option"] {
        background: #FFFFFF !important;
        color: #111827 !important;
    }

    /* Containers and cards */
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
    [data-testid="stExpander"] p,
    [data-testid="stExpander"] span {
        color: #F5F3FF !important;
    }

    /* Buttons */
    [data-testid="stBaseButton-primary"] {
        background: #7C3AED !important;
        color: #FFFFFF !important;
        border: 1px solid #9333EA !important;
        border-radius: 8px !important;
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

    /* Slider */
    [data-testid="stSlider"] label {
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

    /* Tables */
    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        color: #F5F3FF !important;
    }

    /* ========================================================
       JSON VIEWER — FIXED WHITE-ON-WHITE DISPLAY
       ======================================================== */

    [data-testid="stJson"] {
        background: #110B1D !important;
        color: #F5F3FF !important;
        border: 1px solid #493064 !important;
        border-radius: 8px !important;
        padding: 12px !important;
        overflow-x: auto !important;
    }

    [data-testid="stJson"] *,
    [data-testid="stJson"] span,
    [data-testid="stJson"] div,
    [data-testid="stJson"] label,
    [data-testid="stJson"] pre,
    [data-testid="stJson"] code {
        color: #F5F3FF !important;
        -webkit-text-fill-color: #F5F3FF !important;
        background-color: transparent !important;
    }

    /* JSON keys */
    [data-testid="stJson"] .object-key,
    [data-testid="stJson"] .variable-row,
    [data-testid="stJson"] .key,
    [data-testid="stJson"] [class*="key"] {
        color: #C084FC !important;
        -webkit-text-fill-color: #C084FC !important;
    }

    /* JSON string values */
    [data-testid="stJson"] [class*="string"],
    [data-testid="stJson"] [class*="String"] {
        color: #A7F3D0 !important;
        -webkit-text-fill-color: #A7F3D0 !important;
    }

    /* JSON numbers and booleans */
    [data-testid="stJson"] [class*="number"],
    [data-testid="stJson"] [class*="Number"],
    [data-testid="stJson"] [class*="boolean"],
    [data-testid="stJson"] [class*="Boolean"] {
        color: #FBBF24 !important;
        -webkit-text-fill-color: #FBBF24 !important;
    }

    /* JSON expand/collapse controls */
    [data-testid="stJson"] button,
    [data-testid="stJson"] svg,
    [data-testid="stJson"] svg path {
        color: #C084FC !important;
        fill: #C084FC !important;
    }

    /* Code blocks */
    [data-testid="stCode"],
    [data-testid="stCode"] pre,
    [data-testid="stCode"] code {
        background: #110B1D !important;
        color: #E9D5FF !important;
    }

    code {
        color: #E9D5FF !important;
    }

    /* Header */
    header[data-testid="stHeader"] {
        background: #090611 !important;
    }

    /* Dividers */
    hr {
        border-color: #38234F !important;
    }

    /* Page heading */
    .eval-header {
        padding: 0.5rem 0 1.25rem 0;
    }

    .eval-eyebrow {
        color: #C084FC !important;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 0.5rem;
    }

    .eval-title {
        color: #FFFFFF !important;
        font-size: 2.2rem;
        font-weight: 750;
        margin-bottom: 0.35rem;
    }

    .eval-subtitle {
        color: #B9AFCB !important;
        font-size: 0.95rem;
        line-height: 1.6;
        margin-bottom: 1rem;
    }

    /* Metric cards */
    .metric-card {
        background: #171025;
        border: 1px solid #493064;
        border-radius: 12px;
        padding: 1rem;
        min-height: 105px;
    }

    .metric-label {
        color: #B9AFCB !important;
        font-size: 0.82rem;
        margin-bottom: 0.35rem;
    }

    .metric-value {
        color: #FFFFFF !important;
        font-size: 1.65rem;
        font-weight: 700;
    }

    .metric-delta {
        color: #C084FC !important;
        font-size: 0.8rem;
        margin-top: 0.25rem;
    }

    /* Section headings */
    .section-title {
        color: #E9D5FF !important;
        font-size: 1.25rem;
        font-weight: 650;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
    }

    /* Information box */
    .info-box {
        background: #171025;
        border: 1px solid #493064;
        border-radius: 10px;
        padding: 0.9rem 1rem;
        color: #D8CBEA !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Helpers
# ============================================================

def percentage(value):
    if value is None:
        return "N/A"

    try:
        return f"{float(value) * 100:.2f}%"
    except (TypeError, ValueError):
        return "N/A"


def percentage_point_delta(value):
    if value is None:
        return "N/A"

    try:
        value = float(value)
        sign = "+" if value >= 0 else ""
        return f"{sign}{value * 100:.2f} pp"
    except (TypeError, ValueError):
        return "N/A"


def get_classification_metric(report, metric_name):
    if not isinstance(report, dict):
        return None

    classification_metrics = report.get("classification_metrics")

    if not isinstance(classification_metrics, dict):
        return None

    return classification_metrics.get(metric_name)


def get_ablation_metric(report, section, metric_name):
    if not isinstance(report, dict):
        return None

    section_data = report.get(section)

    if not isinstance(section_data, dict):
        return None

    return section_data.get(metric_name)


def get_paired_metric(report, metric_name):
    if not isinstance(report, dict):
        return None

    paired = report.get("paired_comparison")

    if not isinstance(paired, dict):
        return None

    return paired.get(metric_name)


def show_metric_card(label, value, delta=None):
    delta_html = ""

    if delta is not None:
        delta_html = f"""
            <div class="metric-delta">{delta}</div>
        """

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            {delta_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# API Loading
# ============================================================

@st.cache_data(ttl=30, show_spinner=False)
def load_evaluation_data():
    requests = {
        "development": api_client.get_development_evaluation,
        "final_benchmark": api_client.get_final_benchmark_evaluation,
        "development_ablation": api_client.get_development_rag_vs_no_rag,
        "final_ablation": api_client.get_final_rag_vs_no_rag,
    }

    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {
            name: executor.submit(request)
            for name, request in requests.items()
        }

        return {
            name: future.result()
            for name, future in futures.items()
        }


# ============================================================
# Header
# ============================================================

st.markdown(
    """
    <div class="eval-header">
        <div class="eval-eyebrow">INTELLIDESK / MODEL INSIGHTS</div>
        <div class="eval-title">Evaluation & Benchmarking</div>
        <div class="eval-subtitle">
            Measure classification quality, retrieval quality, and the impact
            of retrieval-augmented generation.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Load Reports
# ============================================================

try:
    with st.spinner("Loading evaluation data..."):
        reports = load_evaluation_data()

except APIClientError as exc:
    st.error(
        "Evaluation data could not be loaded. "
        "Please make sure the IntelliDesk backend is running."
    )
    st.caption(f"Details: {exc}")
    st.stop()

except Exception as exc:
    st.error(
        "An unexpected error occurred while loading evaluation data."
    )
    st.caption(f"Details: {exc}")
    st.stop()


development = reports["development"]
final_benchmark = reports["final_benchmark"]

development_ablation = reports["development_ablation"]
final_ablation = reports["final_ablation"]


# ============================================================
# Evaluation Overview
# ============================================================

st.markdown(
    '<div class="section-title">Evaluation Overview</div>',
    unsafe_allow_html=True,
)

overview_col1, overview_col2, overview_col3, overview_col4 = st.columns(4)

with overview_col1:
    total = development.get("total_evaluation_records")
    show_metric_card(
        "Development Cases",
        str(total) if total is not None else "N/A",
    )

with overview_col2:
    evaluated = get_classification_metric(
        development, "evaluated_cases"
    )
    show_metric_card(
        "Development Evaluated",
        str(evaluated) if evaluated is not None else "N/A",
    )

with overview_col3:
    final_total = final_benchmark.get("total_evaluation_records")
    show_metric_card(
        "Final Benchmark Cases",
        str(final_total) if final_total is not None else "N/A",
    )

with overview_col4:
    final_evaluated = get_classification_metric(
        final_benchmark, "evaluated_cases"
    )
    show_metric_card(
        "Final Evaluated",
        str(final_evaluated) if final_evaluated is not None else "N/A",
    )


# ============================================================
# Development vs Final Benchmark
# ============================================================

st.markdown(
    '<div class="section-title">Development vs Final Benchmark</div>',
    unsafe_allow_html=True,
)

comparison_rows = [
    {
        "Metric": "Accuracy",
        "Development": percentage(
            get_classification_metric(development, "accuracy")
        ),
        "Final Benchmark": percentage(
            get_classification_metric(final_benchmark, "accuracy")
        ),
    },
    {
        "Metric": "Macro Precision",
        "Development": percentage(
            get_classification_metric(development, "macro_precision")
        ),
        "Final Benchmark": percentage(
            get_classification_metric(final_benchmark, "macro_precision")
        ),
    },
    {
        "Metric": "Macro Recall",
        "Development": percentage(
            get_classification_metric(development, "macro_recall")
        ),
        "Final Benchmark": percentage(
            get_classification_metric(final_benchmark, "macro_recall")
        ),
    },
    {
        "Metric": "Macro F1",
        "Development": percentage(
            get_classification_metric(development, "macro_f1")
        ),
        "Final Benchmark": percentage(
            get_classification_metric(final_benchmark, "macro_f1")
        ),
    },
    {
        "Metric": "Weighted F1",
        "Development": percentage(
            get_classification_metric(development, "weighted_f1")
        ),
        "Final Benchmark": percentage(
            get_classification_metric(final_benchmark, "weighted_f1")
        ),
    },
]

st.dataframe(
    pd.DataFrame(comparison_rows),
    use_container_width=True,
    hide_index=True,
)


# ============================================================
# Classification Performance
# ============================================================

st.markdown(
    '<div class="section-title">Classification Performance</div>',
    unsafe_allow_html=True,
)

metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    show_metric_card(
        "Accuracy",
        percentage(
            get_classification_metric(development, "accuracy")
        ),
    )

with metric_col2:
    show_metric_card(
        "Macro Precision",
        percentage(
            get_classification_metric(development, "macro_precision")
        ),
    )

with metric_col3:
    show_metric_card(
        "Macro Recall",
        percentage(
            get_classification_metric(development, "macro_recall")
        ),
    )

with metric_col4:
    show_metric_card(
        "Macro F1",
        percentage(
            get_classification_metric(development, "macro_f1")
        ),
    )


# ============================================================
# Per-Class Performance
# ============================================================

st.markdown(
    '<div class="section-title">Per-Class Performance</div>',
    unsafe_allow_html=True,
)

per_class = (
    development
    .get("classification_metrics", {})
    .get("per_class", {})
)

if isinstance(per_class, dict) and per_class:
    per_class_rows = []

    for category, metrics in per_class.items():
        if not isinstance(metrics, dict):
            continue

        per_class_rows.append(
            {
                "Category": category,
                "Support": metrics.get("support", 0),
                "Precision": percentage(metrics.get("precision")),
                "Recall": percentage(metrics.get("recall")),
                "F1": percentage(metrics.get("f1")),
            }
        )

    st.dataframe(
        pd.DataFrame(per_class_rows),
        use_container_width=True,
        hide_index=True,
    )
else:
    st.info("Per-class evaluation data is not available.")


# ============================================================
# Confusion Matrix
# ============================================================

st.markdown(
    '<div class="section-title">Confusion Matrix</div>',
    unsafe_allow_html=True,
)

confusion_matrix = (
    development
    .get("classification_metrics", {})
    .get("confusion_matrix", {})
)

if isinstance(confusion_matrix, dict) and confusion_matrix:
    confusion_df = pd.DataFrame.from_dict(
        confusion_matrix,
        orient="index",
    )
    confusion_df.index.name = "Actual"

    st.dataframe(
        confusion_df,
        use_container_width=True,
    )
else:
    st.info("Confusion matrix is not available.")


# ============================================================
# Retrieval Quality
# ============================================================

st.markdown(
    '<div class="section-title">Retrieval Quality</div>',
    unsafe_allow_html=True,
)

retrieval_metrics = development.get("retrieval_metrics", {})

retrieval_col1, retrieval_col2, retrieval_col3, retrieval_col4 = st.columns(4)

with retrieval_col1:
    show_metric_card(
        "Retrieval Success",
        percentage(retrieval_metrics.get("retrieval_success_rate")),
    )

with retrieval_col2:
    show_metric_card(
        "Reference-Only",
        percentage(retrieval_metrics.get("reference_only_rate")),
    )

with retrieval_col3:
    show_metric_card(
        "Gold Category Retrieved",
        percentage(retrieval_metrics.get("gold_category_retrieval_rate")),
    )

with retrieval_col4:
    average_retrieved = retrieval_metrics.get("average_retrieved_count")

    show_metric_card(
        "Avg. Retrieved",
        (
            f"{float(average_retrieved):.2f}"
            if average_retrieved is not None
            else "N/A"
        ),
    )


# ============================================================
# RAG vs No-RAG
# ============================================================

st.markdown(
    '<div class="section-title">RAG vs No-RAG</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="info-box">
        RAG metrics are taken from the corresponding RAG evaluation report.
        No-RAG metrics are taken from the ablation evaluation.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Accuracy Comparison
# ============================================================

st.markdown("#### Accuracy")

development_rag_accuracy = get_classification_metric(
    development, "accuracy"
)

development_no_rag_accuracy = get_ablation_metric(
    development_ablation, "no_rag_metrics", "accuracy"
)

development_accuracy_difference = None

if (
    development_rag_accuracy is not None
    and development_no_rag_accuracy is not None
):
    development_accuracy_difference = (
        float(development_rag_accuracy)
        - float(development_no_rag_accuracy)
    )

final_rag_accuracy = get_classification_metric(
    final_benchmark, "accuracy"
)

final_no_rag_accuracy = get_ablation_metric(
    final_ablation, "no_rag_metrics", "accuracy"
)

final_accuracy_difference = None

if (
    final_rag_accuracy is not None
    and final_no_rag_accuracy is not None
):
    final_accuracy_difference = (
        float(final_rag_accuracy)
        - float(final_no_rag_accuracy)
    )

accuracy_comparison = pd.DataFrame(
    [
        {
            "Benchmark": "Development",
            "RAG": percentage(development_rag_accuracy),
            "No-RAG": percentage(development_no_rag_accuracy),
            "Difference": percentage_point_delta(
                development_accuracy_difference
            ),
        },
        {
            "Benchmark": "Final Benchmark",
            "RAG": percentage(final_rag_accuracy),
            "No-RAG": percentage(final_no_rag_accuracy),
            "Difference": percentage_point_delta(
                final_accuracy_difference
            ),
        },
    ]
)

st.dataframe(
    accuracy_comparison,
    use_container_width=True,
    hide_index=True,
)


# ============================================================
# Macro F1 Comparison
# ============================================================

st.markdown("#### Macro F1")

development_rag_f1 = get_classification_metric(
    development, "macro_f1"
)

development_no_rag_f1 = get_ablation_metric(
    development_ablation, "no_rag_metrics", "macro_f1"
)

development_f1_difference = None

if (
    development_rag_f1 is not None
    and development_no_rag_f1 is not None
):
    development_f1_difference = (
        float(development_rag_f1)
        - float(development_no_rag_f1)
    )

final_rag_f1 = get_classification_metric(
    final_benchmark, "macro_f1"
)

final_no_rag_f1 = get_ablation_metric(
    final_ablation, "no_rag_metrics", "macro_f1"
)

final_f1_difference = None

if (
    final_rag_f1 is not None
    and final_no_rag_f1 is not None
):
    final_f1_difference = (
        float(final_rag_f1)
        - float(final_no_rag_f1)
    )

f1_comparison = pd.DataFrame(
    [
        {
            "Benchmark": "Development",
            "RAG": percentage(development_rag_f1),
            "No-RAG": percentage(development_no_rag_f1),
            "Difference": percentage_point_delta(
                development_f1_difference
            ),
        },
        {
            "Benchmark": "Final Benchmark",
            "RAG": percentage(final_rag_f1),
            "No-RAG": percentage(final_no_rag_f1),
            "Difference": percentage_point_delta(
                final_f1_difference
            ),
        },
    ]
)

st.dataframe(
    f1_comparison,
    use_container_width=True,
    hide_index=True,
)


# ============================================================
# Paired Case Comparison
# ============================================================

st.markdown("#### Paired Case Comparison")

final_paired_comparison = {
    "Benchmark": "Final Benchmark",
    "RAG Better": get_paired_metric(
        final_ablation, "rag_better_cases"
    ),
    "No-RAG Better": get_paired_metric(
        final_ablation, "no_rag_better_cases"
    ),
    "Both Correct": get_paired_metric(
        final_ablation, "both_correct_cases"
    ),
    "Both Wrong": get_paired_metric(
        final_ablation, "both_wrong_cases"
    ),
}

st.dataframe(
    pd.DataFrame([final_paired_comparison]),
    use_container_width=True,
    hide_index=True,
)


# ============================================================
# Detailed Evaluation Reports
# ============================================================

st.markdown(
    '<div class="section-title">Detailed Evaluation Reports</div>',
    unsafe_allow_html=True,
)


# ============================================================
# Development RAG-vs-No-RAG Report
# ============================================================

with st.expander(
    "Development — RAG vs No-RAG detailed report",
    expanded=False,
):
    st.markdown("##### RAG Evaluation")

    development_rag_report = {
        "evaluation_split": development.get(
            "evaluation_split", "development"
        ),
        "evaluation_timestamp": development.get(
            "evaluation_timestamp"
        ),
        "total_evaluation_records": development.get(
            "total_evaluation_records"
        ),
        "classification_metrics": development.get(
            "classification_metrics", {}
        ),
        "retrieval_metrics": development.get(
            "retrieval_metrics", {}
        ),
    }

    st.json(development_rag_report)

    st.markdown("##### No-RAG Evaluation")

    development_no_rag_metrics = development_ablation.get(
        "no_rag_metrics", {}
    )

    development_no_rag_report = {
        "evaluation_split": development_ablation.get(
            "evaluation_split", "development"
        ),
        "total_cases": development_no_rag_metrics.get("total_cases"),
        "correct_cases": development_no_rag_metrics.get("correct_cases"),
        "accuracy": development_no_rag_metrics.get("accuracy"),
        "macro_precision": development_no_rag_metrics.get("macro_precision"),
        "macro_recall": development_no_rag_metrics.get("macro_recall"),
        "macro_f1": development_no_rag_metrics.get("macro_f1"),
        "weighted_f1": development_no_rag_metrics.get("weighted_f1"),
        "per_class": development_no_rag_metrics.get("per_class", {}),
        "confusion_matrix": development_no_rag_metrics.get(
            "confusion_matrix", {}
        ),
    }

    st.json(development_no_rag_report)

    st.markdown("##### Paired Comparison")

    st.info(
        "Paired case comparison is shown for the final benchmark only."
    )


# ============================================================
# Final Benchmark RAG-vs-No-RAG Report
# ============================================================

with st.expander(
    "Final Benchmark — RAG vs No-RAG detailed report",
    expanded=False,
):
    st.markdown("##### RAG Evaluation")

    final_rag_report = {
        "evaluation_split": final_benchmark.get(
            "evaluation_split", "final_benchmark"
        ),
        "evaluation_timestamp": final_benchmark.get(
            "evaluation_timestamp"
        ),
        "total_evaluation_records": final_benchmark.get(
            "total_evaluation_records"
        ),
        "classification_metrics": final_benchmark.get(
            "classification_metrics", {}
        ),
        "retrieval_metrics": final_benchmark.get(
            "retrieval_metrics", {}
        ),
    }

    st.json(final_rag_report)

    st.markdown("##### No-RAG Evaluation")

    final_no_rag_metrics = final_ablation.get(
        "no_rag_metrics", {}
    )

    final_no_rag_report = {
        "evaluation_split": final_ablation.get(
            "evaluation_split", "final_benchmark"
        ),
        "total_cases": final_no_rag_metrics.get("total_cases"),
        "correct_cases": final_no_rag_metrics.get("correct_cases"),
        "accuracy": final_no_rag_metrics.get("accuracy"),
        "macro_precision": final_no_rag_metrics.get("macro_precision"),
        "macro_recall": final_no_rag_metrics.get("macro_recall"),
        "macro_f1": final_no_rag_metrics.get("macro_f1"),
        "weighted_f1": final_no_rag_metrics.get("weighted_f1"),
        "per_class": final_no_rag_metrics.get("per_class", {}),
        "confusion_matrix": final_no_rag_metrics.get(
            "confusion_matrix", {}
        ),
    }

    st.json(final_no_rag_report)

    st.markdown("##### Paired Comparison")

    final_paired = final_ablation.get(
        "paired_comparison", {}
    )

    st.json(final_paired)


# ============================================================
# Raw Canonical Evaluation Reports
# ============================================================

with st.expander(
    "Raw Development Evaluation Report",
    expanded=False,
):
    st.json(development)

with st.expander(
    "Raw Final Benchmark Evaluation Report",
    expanded=False,
):
    st.json(final_benchmark)
