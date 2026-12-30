
from __future__ import annotations

from datetime import date
from typing import Any, Literal

import pandas as pd
import streamlit as st

from services.api_client import APIClientError, api_client


CATEGORIES = [
    "Excellent",
    "Good",
    "Need Improvements",
    "Poor",
]


def format_percentage(value: float) -> str:
    return f"{value * 100:.1f}%"


def format_count(value: int) -> str:
    return f"{value:,}"


def get_category_counts(
    distribution: list[dict[str, Any]],
) -> dict[str, int]:

    counts = {
        category: 0
        for category in CATEGORIES
    }

    for item in distribution:
        category = item.get("category")

        if category in counts:
            counts[category] = int(item.get("count", 0))

    return counts


def render_category_badge(category: str) -> None:

    colors: dict[
        str,
        Literal["red", "orange", "blue", "green", "gray"],
    ] = {
        "Excellent": "green",
        "Good": "blue",
        "Need Improvements": "orange",
        "Poor": "red",
    }

    if hasattr(st, "badge"):
        st.badge(
            category,
            color=colors.get(category, "gray"),
        )
    else:
        st.caption(category)


# ============================================================
# Daily trend dataframe
# ============================================================

def build_trend_dataframe(
    category_trends: list[dict[str, Any]],
) -> pd.DataFrame:

    if not category_trends:
        return pd.DataFrame()

    rows = []

    for item in category_trends:

        raw_date = item.get("date")
        category = item.get("category")

        if not raw_date or category not in CATEGORIES:
            continue

        parsed_date = pd.to_datetime(
            raw_date,
            errors="coerce",
        )

        if pd.isna(parsed_date):
            continue

        rows.append({
            "Date": parsed_date.strftime("%Y-%m-%d"),
            "Category": category,
            "Feedback": int(item.get("count", 0)),
        })

    if not rows:
        return pd.DataFrame()

    raw_dataframe = pd.DataFrame(rows)

    grouped = (
        raw_dataframe
        .groupby(
            ["Date", "Category"],
            as_index=False,
        )["Feedback"]
        .sum()
    )

    trend_dataframe = grouped.pivot(
        index="Date",
        columns="Category",
        values="Feedback",
    )

    trend_dataframe = trend_dataframe.reindex(
        columns=CATEGORIES,
        fill_value=0,
    ).fillna(0)

    trend_dataframe = trend_dataframe.astype(int)

    return trend_dataframe.sort_index()


def render_metric_group(
    items: list[tuple[str, str, str]],
) -> None:

    columns = st.columns(len(items))

    for column, (label, value, help_text) in zip(columns, items):

        with column:

            with st.container(border=True):

                st.metric(
                    label=label,
                    value=value,
                    help=help_text,
                )


# ============================================================
# Theme styling
# ============================================================

st.markdown(
    """
    <style>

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
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    h1, h2, h3, h4, h5, h6,
    label, small {
        color: #F5F3FF !important;
    }

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {
        color: #B9AFCB !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(
            145deg,
            #171025,
            #100B1B
        ) !important;

        border: 1px solid #35234D !important;
        border-radius: 15px !important;

        box-shadow:
            0 5px 20px rgba(0, 0, 0, 0.20);
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p {
        color: #B9AFCB !important;
    }

    [data-testid="stMetricValue"] {
        color: #C084FC !important;
        font-weight: 750 !important;
    }

    [data-testid="stMetricDelta"] {
        color: #D8B4FE !important;
    }

    [data-baseweb="input"],
    [data-baseweb="textarea"],
    [data-baseweb="select"] > div,
    [data-testid="stDateInput"] input {

        background: #FFFFFF !important;
        color: #111827 !important;

        border-color: #A78BFA !important;
        border-radius: 8px !important;
    }

    [data-baseweb="input"] *,
    [data-baseweb="textarea"] *,
    [data-baseweb="select"] *,
    [data-testid="stDateInput"] input {

        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;

        caret-color: #7C3AED !important;
    }

    [data-testid="stDateInput"] input::placeholder {
        color: #6B7280 !important;
        -webkit-text-fill-color: #6B7280 !important;
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"] {

        background: #FFFFFF !important;
        color: #111827 !important;
    }

    [role="option"] {
        color: #111827 !important;
    }

    [role="option"]:hover {
        background: #EDE9FE !important;
    }

    [data-testid="stExpander"] {

        background: #151020 !important;
        border: 1px solid #35234D !important;
        border-radius: 12px !important;
    }

    [data-testid="stExpander"] summary {
        color: #F5F3FF !important;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {

        background: #151020 !important;
        border: 1px solid #35234D !important;
        border-radius: 10px !important;
    }

    [data-testid="stAlert"] {
        border-radius: 10px !important;
    }

    hr {
        border-color: #35234D !important;
    }

    .stButton > button {

        background: linear-gradient(
            135deg,
            #7C3AED,
            #9333EA
        ) !important;

        color: #FFFFFF !important;
        border: 1px solid #9333EA !important;

        border-radius: 9px !important;
        font-weight: 600 !important;
    }

    .stButton > button:hover {

        background: #6D28D9 !important;
        border-color: #A855F7 !important;

        color: #FFFFFF !important;
    }

    header[data-testid="stHeader"] {
        background: #090611 !important;
    }

    section[data-testid="stSidebar"] {
        background: #100B1B !important;
    }

    a {
        color: #C084FC !important;
    }

    [data-testid="stVegaLiteChart"],
    [data-testid="stArrowVegaLiteChart"],
    [data-testid="stPlotlyChart"] {

        background: #151020 !important;
        border-radius: 10px !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Dashboard header
# ============================================================

st.caption("INTELLIDESK ANALYTICS")

st.title("Customer Feedback Dashboard")

st.write(
    "Monitor customer satisfaction, confidence, recurring concerns, "
    "and feedback requiring attention across your analyzed dataset."
)


# ============================================================
# Filters
# ============================================================

with st.expander(
    "Filter your analytics",
    expanded=False,
):

    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:

        selected_category = st.selectbox(
            "Category",
            ["All", *CATEGORIES],
            index=0,
        )

    with filter_col2:

        start_date = st.date_input(
            "Start date",
            value=None,
            key="dashboard_start_date",
        )

    with filter_col3:

        end_date = st.date_input(
            "End date",
            value=None,
            key="dashboard_end_date",
        )


if (
    start_date is not None
    and end_date is not None
    and start_date > end_date
):

    st.error("Start date cannot be later than end date.")
    st.stop()


category_filter = (
    None
    if selected_category == "All"
    else selected_category
)

start_date_value: date | None = start_date
end_date_value: date | None = end_date


# ============================================================
# Fetch analytics
# ============================================================

try:

    with st.spinner("Loading IntelliDesk analytics..."):

        analytics = api_client.get_analytics(
            keyword_limit=15,
            recent_limit=10,
            category=category_filter,

            start_date=(
                start_date_value.isoformat()
                if start_date_value
                else None
            ),

            end_date=(
                end_date_value.isoformat()
                if end_date_value
                else None
            ),
        )

except APIClientError as exc:

    st.error(str(exc))
    st.stop()


# ============================================================
# Extract analytics data
# ============================================================

total_feedback = int(
    analytics.get("total_feedback", 0)
)

average_confidence = float(
    analytics.get("average_confidence", 0.0)
)

category_distribution = analytics.get(
    "category_distribution",
    [],
)

confidence_distribution = analytics.get(
    "confidence_distribution",
    [],
)

attention = analytics.get(
    "attention",
    {},
)

flagged_keywords = analytics.get(
    "flagged_keywords",
    [],
)

category_trends = analytics.get(
    "category_trends",
    [],
)

recent_feedback = analytics.get(
    "recent_feedback",
    [],
)

category_counts = get_category_counts(
    category_distribution
)

excellent_count = category_counts["Excellent"]
good_count = category_counts["Good"]

need_improvements_count = category_counts[
    "Need Improvements"
]

poor_count = category_counts["Poor"]


# ============================================================
# Empty dataset handling
# ============================================================

if total_feedback == 0:

    st.divider()

    st.info(
        "No analyzed feedback matches the selected filters. "
        "Try changing the category or date range, or upload feedback "
        "from the Analyze Feedback page."
    )


# ============================================================
# Overview
# ============================================================

st.divider()

st.subheader("Overview")

st.caption(
    "Key indicators for the currently selected dataset."
)

render_metric_group([
    (
        "Total Feedback",
        format_count(total_feedback),
        "Number of analyzed feedback records.",
    ),

    (
        "Average Confidence",
        format_percentage(average_confidence),
        "Mean model confidence across selected records.",
    ),

    (
        "Excellent",
        format_count(excellent_count),
        "Feedback classified as Excellent.",
    ),
])

st.write("")

render_metric_group([
    (
        "Good",
        format_count(good_count),
        "Feedback classified as Good.",
    ),

    (
        "Need Improvements",
        format_count(need_improvements_count),
        "Feedback containing specific service gaps.",
    ),

    (
        "Poor",
        format_count(poor_count),
        "Feedback classified as Poor.",
    ),
])


# ============================================================
# Distribution charts
# ============================================================

st.divider()

st.subheader("Distributions")

st.caption(
    "Explore customer experience categories and model confidence."
)

left_column, right_column = st.columns(2)


with left_column:

    with st.container(border=True):

        st.markdown("**Customer Experience Distribution**")

        st.caption(
            "Feedback distribution across the four classification categories."
        )

        if category_distribution:

            category_chart_data = pd.DataFrame([
                {
                    "Category": category,
                    "Feedback": category_counts[category],
                }
                for category in CATEGORIES
            ]).set_index("Category")

            st.bar_chart(
                category_chart_data,
                y="Feedback",
                horizontal=True,
                use_container_width=True,
                height=300,
            )

        else:

            st.info(
                "No category data is available for these filters."
            )


with right_column:

    with st.container(border=True):

        st.markdown("**Confidence Distribution**")

        st.caption(
            "Understand the confidence levels of analyzed feedback."
        )

        if confidence_distribution:

            confidence_order = [
                "High",
                "Medium",
                "Low",
            ]

            confidence_counts = {
                item["band"]: int(item["count"])
                for item in confidence_distribution
            }

            confidence_chart_data = pd.DataFrame([
                {
                    "Confidence Band": band,
                    "Feedback": confidence_counts.get(band, 0),
                }
                for band in confidence_order
            ]).set_index("Confidence Band")

            st.bar_chart(
                confidence_chart_data,
                y="Feedback",
                horizontal=True,
                use_container_width=True,
                height=300,
            )

        else:

            st.info(
                "No confidence data is available for these filters."
            )


# ============================================================
# Category performance
# ============================================================

st.divider()

st.subheader("Category Performance")

st.caption(
    "Detailed category-level distribution across the selected dataset."
)

if category_distribution:

    category_table = pd.DataFrame([

        {
            "Category": category,

            "Feedback": category_counts[category],

            "Share": next(
                (
                    f'{item["percentage"]:.1f}%'
                    for item in category_distribution
                    if item["category"] == category
                ),
                "0.0%",
            ),
        }

        for category in CATEGORIES

    ])

    st.dataframe(
        category_table,
        use_container_width=True,
        hide_index=True,
    )

else:

    st.info("No category records are available.")


# ============================================================
# Attention required
# ============================================================

st.divider()

st.subheader("Attention Required")

st.caption(
    "Feedback categories that may need operational attention or human review."
)

attention_col1, attention_col2, attention_col3 = st.columns(3)


with attention_col1:

    with st.container(border=True):

        st.metric(
            "Poor Feedback",
            format_count(poor_count),
        )

        st.caption(
            "Strong negative customer experience"
        )


with attention_col2:

    with st.container(border=True):

        st.metric(
            "Need Improvements",
            format_count(need_improvements_count),
        )

        st.caption(
            "Specific service gaps and concerns"
        )


with attention_col3:

    with st.container(border=True):

        low_confidence_count = int(
            attention.get("low_confidence_count", 0)
        )

        st.metric(
            "Low Confidence",
            format_count(low_confidence_count),
        )

        st.caption(
            "Records that may benefit from human review"
        )


# ============================================================
# Signals and keywords
# ============================================================

st.divider()

st.subheader("Signals")

st.caption(
    "Recurring keywords and confidence-band details."
)

keyword_column, confidence_column = st.columns(2)


with keyword_column:

    with st.container(border=True):

        st.markdown("**Frequently Flagged Keywords**")

        st.caption(
            "Keywords identified by the classification pipeline."
        )

        if flagged_keywords:

            keyword_table = pd.DataFrame([

                {
                    "Keyword": item["keyword"],
                    "Occurrences": item["count"],
                }

                for item in flagged_keywords

            ])

            st.dataframe(
                keyword_table,
                use_container_width=True,
                hide_index=True,
            )

        else:

            st.info(
                "No flagged keywords are available."
            )


with confidence_column:

    with st.container(border=True):

        st.markdown("**Confidence Bands**")

        st.caption(
            "Distribution of model confidence across analyzed feedback."
        )

        if confidence_distribution:

            confidence_order = [
                "High",
                "Medium",
                "Low",
            ]

            ordered_confidence = sorted(
                confidence_distribution,

                key=lambda item: (
                    confidence_order.index(item["band"])
                    if item["band"] in confidence_order
                    else 99
                ),
            )

            confidence_table = pd.DataFrame([

                {
                    "Band": item["band"],

                    "Range": (
                        f'{item["min_confidence"] * 100:.0f}%'
                        " – "
                        f'{item["max_confidence"] * 100:.0f}%'
                    ),

                    "Feedback": item["count"],

                    "Share": (
                        f'{item["percentage"]:.1f}%'
                    ),
                }

                for item in ordered_confidence

            ])

            st.dataframe(
                confidence_table,
                use_container_width=True,
                hide_index=True,
            )

        else:

            st.info(
                "No confidence-band data is available."
            )


# ============================================================
# Feedback trend - daily dates
# ============================================================

st.divider()

st.subheader("Feedback Trend")

st.caption(
    "Daily category counts based on feedback creation dates."
)

trend_dataframe = build_trend_dataframe(
    category_trends
)

if not trend_dataframe.empty:

    st.line_chart(
        trend_dataframe,
        use_container_width=True,
        height=350,
    )

    st.caption(
        "Each point represents the number of feedback records "
        "created on that calendar date."
    )

else:

    st.info(
        "Not enough timestamped feedback is available to display a trend."
    )


# ============================================================
# Recent feedback
# ============================================================

st.divider()

st.subheader("Recent Feedback")

st.caption(
    "Most recently analyzed customer feedback records."
)

if recent_feedback:

    for item in recent_feedback:

        filename = item.get(
            "filename",
            "Unknown file",
        )

        feedback_id = item.get(
            "feedback_id",
            "Unknown",
        )

        category = item.get(
            "category",
            "Unknown",
        )

        confidence = float(
            item.get("confidence", 0.0)
        )

        created_at = item.get(
            "created_at",
            "",
        )

        with st.container(border=True):

            top_col, category_col, confidence_col = st.columns(
                [4.5, 1.5, 1.2],
                vertical_alignment="center",
            )

            with top_col:

                st.markdown(f"**{filename}**")

                st.caption(
                    f"Feedback ID: {feedback_id}"
                )

            with category_col:

                st.caption("CATEGORY")

                render_category_badge(category)

            with confidence_col:

                st.caption("CONFIDENCE")

                st.write(
                    format_percentage(confidence)
                )

            if created_at:

                st.caption(
                    f"Created: {created_at}"
                )

else:

    st.info(
        "No recent feedback records are available."
    )
