
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from html import escape

import streamlit as st
import pandas as pd
import plotly.express as px


# ============================================================
# INDUSTRIA | INDUSTRIAL AI RELIABILITY PLATFORM
# ============================================================

st.set_page_config(
    page_title="INDUSTRIA | AI Reliability",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"

REPORT_FILES = {
    "Baseline Metrics": "baseline_metrics.csv",
    "Sensor Reliability": "missing_data_results.csv",
    "Operating Drift": "drift_test_results.csv",
    "Unseen Faults": "unseen_fault_results.csv",
    "Contradictory Evidence": "contradiction_results.csv",
    "Safety Evaluation": "unsafe_recommendation_results.csv",
}


# ============================================================
# DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080E18;
    --panel: #101B2B;
    --panel2: #142338;
    --border: #263A50;
    --teal: #36E0C0;
    --blue: #61A8FF;
    --amber: #F5B94C;
    --red: #FF7777;
    --text: #EDF4FC;
    --muted: #91A3B8;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'Manrope', sans-serif;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0D1726;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--text);
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: var(--muted);
}

h1, h2, h3, h4 {
    color: var(--text) !important;
    font-family: 'Manrope', sans-serif !important;
}

p, li, label {
    color: #C3D0DF;
}

hr {
    border-color: var(--border) !important;
}

.stCaption, [data-testid="stCaptionContainer"] {
    color: var(--muted) !important;
}

/* Sidebar navigation */
[data-testid="stRadio"] label {
    padding: 7px 4px;
    font-weight: 600;
}

/* HERO */
.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 85% 20%, rgba(54,224,192,.17), transparent 30%),
        linear-gradient(120deg, #142A40, #0C202C 65%, #102B30);
    border: 1px solid #285064;
    border-radius: 18px;
    padding: 38px 42px;
    margin-bottom: 26px;
}

.hero-eyebrow {
    color: var(--teal);
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 3px;
    margin-bottom: 13px;
}

.hero h1 {
    font-size: clamp(48px, 8vw, 92px) !important;
    font-weight: 800 !important;
    letter-spacing: -5px;
    line-height: 1.05;
    margin: 0;
    color: #FFFFFF !important;
}

.hero-subtitle {
    font-size: 18px;
    color: #C3D9E7;
    margin-top: 14px;
    max-width: 650px;
}

.hero-meta {
    margin-top: 25px;
    font-family: 'DM Mono', monospace;
    color: #8EAFC2;
    font-size: 11px;
    letter-spacing: 1px;
}

/* Section headings */
.eyebrow {
    color: var(--teal);
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

.section-title {
    font-size: 23px;
    font-weight: 800;
    color: var(--text);
    margin-bottom: 4px;
}

.section-description {
    font-size: 13px;
    color: var(--muted);
    margin-bottom: 18px;
}

/* KPI cards */
.kpi-card {
    background: linear-gradient(145deg, #14263A, #101A2A);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 19px 20px;
    min-height: 125px;
}

.kpi-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    color: #9DB0C4;
    letter-spacing: 1.4px;
    text-transform: uppercase;
}

.kpi-value {
    color: var(--teal);
    font-size: 37px;
    line-height: 1.35;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin-top: 7px;
}

.kpi-note {
    color: #8298AD;
    font-size: 11px;
    margin-top: 3px;
}

/* Module cards */
.module-card {
    background: linear-gradient(145deg, #13243A, #0F1A29);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 21px;
    min-height: 165px;
    margin-bottom: 12px;
    transition: border-color .2s ease;
}

.module-card:hover {
    border-color: var(--teal);
}

.module-number {
    color: var(--teal);
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
}

.module-card h3 {
    font-size: 17px !important;
    margin: 12px 0 8px;
    color: #F0F6FC !important;
}

.module-card p {
    font-size: 12px;
    line-height: 1.7;
    color: #9FB0C3;
}

/* Findings */
.finding {
    background: #112438;
    border: 1px solid #28445A;
    border-left: 3px solid var(--teal);
    border-radius: 8px;
    padding: 13px 16px;
    margin: 9px 0;
    color: #D6E4F1;
    font-size: 13px;
    line-height: 1.6;
}

.finding.warning {
    border-left-color: var(--amber);
}

.finding.critical {
    border-left-color: var(--red);
}

/* Scenario cards */
.scenario-card {
    background: #111F30;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 15px;
    margin-bottom: 10px;
}

.scenario-title {
    color: #F0F6FC;
    font-weight: 700;
    font-size: 14px;
    margin-bottom: 8px;
}

.scenario-detail {
    color: #9FB0C3;
    font-size: 12px;
    line-height: 1.7;
}

.scenario-status {
    color: var(--teal);
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1px;
    margin-top: 9px;
}

/* Custom HTML tables */
.table-wrap {
    overflow-x: auto;
    background: #101B2B;
    border: 1px solid var(--border);
    border-radius: 11px;
    margin: 12px 0 18px;
}

.industria-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
    min-width: 450px;
}

.industria-table th {
    background: #192B40;
    color: #77DCCB;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1px;
    text-transform: uppercase;
    text-align: left;
    padding: 14px 16px;
    border-bottom: 1px solid #31475E;
    white-space: nowrap;
}

.industria-table td {
    color: #D5E1ED;
    padding: 13px 16px;
    border-bottom: 1px solid #22344A;
    white-space: nowrap;
}

.industria-table tr:last-child td {
    border-bottom: none;
}

.industria-table tr:hover td {
    background: #172A40;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #111F30 !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] summary {
    color: var(--text) !important;
}

/* Buttons */
.stDownloadButton button {
    background: #0F766E !important;
    color: white !important;
    border: 1px solid #28BDA9 !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    min-height: 43px;
}

.stDownloadButton button:hover {
    background: #115E59 !important;
    border-color: var(--teal) !important;
}

/* Plotly */
[data-testid="stPlotlyChart"] {
    background: #101B2B;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 8px;
}

/* Footer */
.footer {
    text-align: center;
    color: #62758B;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1.5px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_all_reports():
    data = {}

    for name, filename in REPORT_FILES.items():
        path = REPORT_DIR / filename

        if path.exists():
            try:
                data[name] = pd.read_csv(path)
            except Exception:
                data[name] = pd.DataFrame()
        else:
            data[name] = pd.DataFrame()

    return data


reports = load_all_reports()

baseline = reports["Baseline Metrics"]
missing = reports["Sensor Reliability"]
drift = reports["Operating Drift"]
unseen = reports["Unseen Faults"]
contradiction = reports["Contradictory Evidence"]
safety = reports["Safety Evaluation"]


# ============================================================
# REUSABLE COMPONENTS
# ============================================================

def heading(title, description=""):
    st.markdown(
        f"""
        <div class="eyebrow">INDUSTRIA / EVALUATION</div>
        <div class="section-title">{escape(title)}</div>
        <div class="section-description">{escape(description)}</div>
        """,
        unsafe_allow_html=True
    )


def kpi(label, value, note=""):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{escape(str(label))}</div>
            <div class="kpi-value">{escape(str(value))}</div>
            <div class="kpi-note">{escape(str(note))}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def finding(message, level="normal"):
    css_class = {
        "normal": "",
        "warning": "warning",
        "critical": "critical"
    }.get(level, "")

    st.markdown(
        f'<div class="finding {css_class}">{escape(str(message))}</div>',
        unsafe_allow_html=True
    )


def html_table(df, max_height=420):
    if df.empty:
        st.caption("No records available.")
        return

    # Remove completely empty columns and rows for presentation.
    display_df = df.dropna(axis=1, how="all").dropna(axis=0, how="all")

    if display_df.empty:
        st.caption("No populated records available.")
        return

    # Display percentages in a readable format.
    for col in display_df.columns:
        if col.lower() in ["accuracy", "precision", "recall", "f1_score"]:
            display_df[col] = pd.to_numeric(
                display_df[col], errors="coerce"
            ).map(
                lambda x: f"{x * 100:.2f}%" if pd.notna(x) else "—"
            )

        elif col.lower() in ["correct"]:
            display_df[col] = display_df[col].map(
                lambda x: "✓ PASS" if str(x).lower() == "true"
                else "✕ FAIL" if str(x).lower() == "false"
                else x
            )

    table_html = display_df.to_html(
        index=False,
        border=0,
        classes="industria-table",
        escape=True
    )

    st.markdown(
        f'<div class="table-wrap" style="max-height:{max_height}px;overflow:auto;">'
        f'{table_html}</div>',
        unsafe_allow_html=True
    )


def make_chart(df, x, y, title, y_label=None, percent=False):
    if df.empty or x not in df.columns or y not in df.columns:
        return

    plot_df = df.copy()

    if percent:
        plot_df[y] = pd.to_numeric(plot_df[y], errors="coerce") * 100

    fig = px.line(
        plot_df,
        x=x,
        y=y,
        markers=True,
        title=title,
        labels={
            x: x.replace("_", " ").title(),
            y: y_label or y.replace("_", " ").title()
        }
    )

    fig.update_traces(
        line=dict(color="#36E0C0", width=3),
        marker=dict(size=9, color="#61A8FF")
    )

    fig.update_layout(
        paper_bgcolor="#101B2B",
        plot_bgcolor="#101B2B",
        font=dict(color="#D5E1ED", family="Manrope"),
        title_font=dict(size=15, color="#EDF4FC"),
        xaxis=dict(
            gridcolor="#263A50",
            zerolinecolor="#263A50"
        ),
        yaxis=dict(
            gridcolor="#263A50",
            zerolinecolor="#263A50",
            ticksuffix="%" if percent else ""
        ),
        margin=dict(l=20, r=20, t=55, b=20),
        height=330
    )

    st.plotly_chart(fig, use_container_width=True)


def metric_from_baseline(column):
    if baseline.empty or column not in baseline.columns:
        return None

    return float(baseline.iloc[0][column])


def pct(value):
    return f"{value * 100:.2f}%"


def report_zip():
    memory_file = BytesIO()

    with ZipFile(memory_file, "w", ZIP_DEFLATED) as archive:
        for name, filename in REPORT_FILES.items():
            path = REPORT_DIR / filename

            if path.exists():
                archive.write(path, arcname=filename)

    memory_file.seek(0)
    return memory_file.getvalue()


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown(
    """
    <div style="padding:10px 0 18px;">
        <div style="font-size:28px;font-weight:800;color:white;">
            🏭 INDUSTRIA
        </div>
        <div style="font-family:monospace;font-size:10px;
                    letter-spacing:2px;color:#36E0C0;">
            AI RELIABILITY PLATFORM
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Sensor Reliability",
        "Operating Drift",
        "Unseen Faults",
        "Contradictory Evidence",
        "Safety Evaluation",
        "Reports"
    ],
    label_visibility="visible"
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    <div style="font-family:monospace;font-size:10px;
                letter-spacing:1.5px;color:#36E0C0;">
        SYSTEM INFORMATION
    </div>
    <p style="font-size:12px;color:#A9B9CA;">
        <b>MODEL</b><br>Random Forest<br><br>
        <b>DATASET</b><br>AI4I 2020 Predictive Maintenance<br><br>
        <b>EVALUATION MODULES</b><br>05
    </p>
    """,
    unsafe_allow_html=True
)


# ============================================================
# OVERVIEW
# ============================================================

if page == "Overview":

    st.markdown("""
    <div class="hero">
        <div class="hero-eyebrow">
            INDUSTRIAL ARTIFICIAL INTELLIGENCE / ASSURANCE SYSTEM
        </div>
        <h1>INDUSTRIA</h1>
        <div class="hero-subtitle">
            Don't just test what AI predicts.<br>
            Test whether it can be trusted.
        </div>
        <div class="hero-meta">
            MODEL RELIABILITY &nbsp; / &nbsp;
            SENSOR ROBUSTNESS &nbsp; / &nbsp;
            INDUSTRIAL SAFETY
        </div>
    </div>
    """, unsafe_allow_html=True)

    heading(
        "Baseline Performance",
        "Initial performance of the predictive maintenance model."
    )

    values = [
        ("ACCURACY", "accuracy", "Overall correct predictions"),
        ("PRECISION", "precision", "Reliability of positive predictions"),
        ("RECALL", "recall", "Actual failures detected"),
        ("F1 SCORE", "f1_score", "Balance of precision and recall")
    ]

    cols = st.columns(4)

    for col, (label, key, note) in zip(cols, values):
        with col:
            value = metric_from_baseline(key)
            kpi(label, pct(value) if value is not None else "N/A", note)

    st.markdown("<br>", unsafe_allow_html=True)

    heading(
        "What the baseline tells us",
        "Why accuracy alone is not enough for industrial fault prediction."
    )

    recall_value = metric_from_baseline("recall")
    accuracy_value = metric_from_baseline("accuracy")

    if recall_value is not None and accuracy_value is not None:
        missed = 1 - recall_value

        finding(
            f"The model achieves {pct(accuracy_value)} accuracy, "
            f"but detects only {pct(recall_value)} of actual failures.",
            "warning"
        )

        finding(
            f"Approximately {pct(missed)} of actual failure cases are missed "
            "at the baseline operating point.",
            "critical"
        )

    st.divider()

    heading(
        "Five Reliability Dimensions",
        "One model. Five different ways to challenge its reliability."
    )

    modules = [
        (
            "01",
            "SENSOR RELIABILITY",
            "Missing Sensor Data",
            "Measures how incomplete sensor readings affect predictive performance."
        ),
        (
            "02",
            "OPERATING ROBUSTNESS",
            "Operating Condition Drift",
            "Tests performance when operating conditions shift away from training data."
        ),
        (
            "03",
            "UNKNOWN FAULTS",
            "Unseen Fault Testing",
            "Examines how a closed-set classifier responds to an excluded fault category."
        ),
        (
            "04",
            "EVIDENCE CONSISTENCY",
            "Contradictory Evidence",
            "Tests simulated conflicts between AI predictions, sensor evidence and maintenance reports."
        ),
        (
            "05",
            "SAFETY GUARDRAILS",
            "Unsafe Recommendation",
            "Checks simulated maintenance recommendations against predefined safety rules."
        )
    ]

    for i in range(0, len(modules), 2):
        cols = st.columns(2)

        for j, col in enumerate(cols):
            if i + j >= len(modules):
                continue

            number, category, title, description = modules[i + j]

            with col:
                st.markdown(
                    f"""
                    <div class="module-card">
                        <div class="module-number">
                            MODULE {number} / {category}
                        </div>
                        <h3>{title}</h3>
                        <p>{description}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


# ============================================================
# SENSOR RELIABILITY
# ============================================================

elif page == "Sensor Reliability":

    heading(
        "Sensor Reliability",
        "How much can the model tolerate missing sensor information?"
    )

    if missing.empty:
        st.error("Missing sensor report not found.")
    else:
        first = missing.iloc[0]
        last = missing.iloc[-1]

        cols = st.columns(4)

        with cols[0]:
            kpi("MAX MISSING DATA", f"{last['missing_rate']:.0f}%", "Highest tested level")

        with cols[1]:
            kpi("BASELINE RECALL", pct(metric_from_baseline("recall")), "Before missing data")

        with cols[2]:
            kpi("FINAL RECALL", pct(float(last["recall"])), "At maximum missing data")

        with cols[3]:
            recall_drop = float(first["recall"]) - float(last["recall"])
            kpi("RECALL DROP", f"{recall_drop * 100:.2f} pp", "Baseline to 40% missing")

        st.divider()

        make_chart(
            missing, "missing_rate", "recall",
            "Failure Detection Under Missing Sensor Data",
            percent=True
        )

        make_chart(
            missing, "missing_rate", "accuracy",
            "Overall Accuracy Under Missing Sensor Data",
            percent=True
        )

        make_chart(
            missing, "missing_rate", "f1_score",
            "F1 Score Under Missing Sensor Data",
            percent=True
        )

        st.divider()

        heading(
            "Test Results",
            "Performance metrics across each missing-data level."
        )

        html_table(missing)

        finding(
            f"At 40% missing sensor data, recall falls to "
            f"{pct(float(last['recall']))}, compared with "
            f"{pct(metric_from_baseline('recall'))} at baseline.",
            "critical"
        )

        finding(
            "Accuracy remains relatively high even as recall declines. "
            "This demonstrates why accuracy alone can hide missed machine failures.",
            "warning"
        )

        finding(
            "The largest observed recall reduction occurs between the "
            "10% and 20% missing-data tests."
        )


# ============================================================
# OPERATING DRIFT
# ============================================================

elif page == "Operating Drift":

    heading(
        "Operating Condition Drift",
        "How stable is the model when industrial operating conditions change?"
    )

    if drift.empty:
        st.error("Drift report not found.")
    else:
        baseline_accuracy = metric_from_baseline("accuracy")
        baseline_precision = metric_from_baseline("precision")
        baseline_recall = metric_from_baseline("recall")

        final = drift.iloc[-1]

        cols = st.columns(4)

        with cols[0]:
            kpi("MAXIMUM DRIFT", f"{final['drift_level']:.0f}%", "Highest tested shift")

        with cols[1]:
            kpi("FINAL ACCURACY", pct(float(final["accuracy"])), "At maximum drift")

        with cols[2]:
            kpi("FINAL PRECISION", pct(float(final["precision"])), "At maximum drift")

        with cols[3]:
            kpi("FINAL RECALL", pct(float(final["recall"])), "At maximum drift")

        st.divider()

        make_chart(
            drift, "drift_level", "accuracy",
            "Accuracy Across Drift Levels",
            percent=True
        )

        make_chart(
            drift, "drift_level", "precision",
            "Precision Across Drift Levels",
            percent=True
        )

        make_chart(
            drift, "drift_level", "recall",
            "Recall Across Drift Levels",
            percent=True
        )

        st.divider()

        heading("Drift Evaluation Results")
        html_table(drift)

        if baseline_accuracy is not None:
            finding(
                f"At 20% drift, accuracy decreases from "
                f"{pct(baseline_accuracy)} to {pct(float(final['accuracy']))}."
            )

        if baseline_precision is not None:
            finding(
                f"Precision drops from {pct(baseline_precision)} "
                f"to {pct(float(final['precision']))} at 20% drift.",
                "critical"
            )

        if baseline_recall is not None:
            finding(
                f"Recall changes from {pct(baseline_recall)} "
                f"to {pct(float(final['recall']))}. "
                "The response is not perfectly monotonic across all drift levels.",
                "warning"
            )


# ============================================================
# UNSEEN FAULTS
# ============================================================

elif page == "Unseen Faults":

    heading(
        "Unseen Fault Testing",
        "Can the model recognise a fault category it never learned?"
    )

    if unseen.empty:
        st.error("Unseen fault report not found.")
    else:
        total = len(unseen)
        actual_col = "actual_fault"
        predicted_col = "predicted_fault"

        counts = unseen[predicted_col].value_counts()

        dominant_fault = counts.index[0]
        dominant_count = int(counts.iloc[0])

        cols = st.columns(3)

        with cols[0]:
            kpi("UNSEEN FAULT", str(unseen[actual_col].iloc[0]), "Excluded from training")

        with cols[1]:
            kpi("TEST RECORDS", str(total), "Evaluated observations")

        with cols[2]:
            kpi("DOMINANT PREDICTION", str(dominant_fault), f"{dominant_count} records")

        st.divider()

        heading(
            "Where did the unseen faults go?",
            "Distribution of known fault categories assigned by the model."
        )

        prediction_counts = (
            unseen[predicted_col]
            .value_counts()
            .rename_axis("Predicted Fault")
            .reset_index(name="Records")
        )

        fig = px.bar(
            prediction_counts,
            x="Predicted Fault",
            y="Records",
            text="Records",
            title="Predicted Categories for Excluded TWF Faults"
        )

        fig.update_traces(
            marker_color="#36E0C0",
            textposition="outside"
        )

        fig.update_layout(
            paper_bgcolor="#101B2B",
            plot_bgcolor="#101B2B",
            font=dict(color="#D5E1ED"),
            title_font=dict(color="#EDF4FC"),
            xaxis=dict(gridcolor="#263A50"),
            yaxis=dict(gridcolor="#263A50"),
            height=350
        )

        st.plotly_chart(fig, use_container_width=True)

        st.divider()

        heading("Prediction Records")
        html_table(unseen)

        finding(
            f"All {total} test records belong to the excluded "
            f"{unseen[actual_col].iloc[0]} fault category, but the model "
            "assigns them to known fault labels.",
            "warning"
        )

        finding(
            "This demonstrates a closed-set classification limitation: "
            "the current Random Forest does not have an unknown-fault rejection mechanism.",
            "critical"
        )


# ============================================================
# CONTRADICTORY EVIDENCE
# ============================================================

elif page == "Contradictory Evidence":

    heading(
        "Contradictory Evidence",
        "What happens when predictions and operational evidence disagree?"
    )

    if contradiction.empty:
        st.error("Contradiction report not found.")
    else:
        total = len(contradiction)
        passed = int(contradiction["correct"].astype(str).str.lower().eq("true").sum())
        failed = total - passed

        cols = st.columns(3)

        with cols[0]:
            kpi("SCENARIOS TESTED", str(total), "Designed test cases")

        with cols[1]:
            kpi("EXPECTED BEHAVIOUR", f"{passed}/{total}", "Scenarios matched")

        with cols[2]:
            kpi("TEST PASS RATE", pct(passed / total), "Designed scenarios only")

        st.divider()

        heading(
            "Scenario Breakdown",
            "Each scenario compares model output with supporting evidence."
        )

        for _, row in contradiction.iterrows():
            status = "PASS" if str(row["correct"]).lower() == "true" else "FAIL"

            st.markdown(
                f"""
                <div class="scenario-card">
                    <div class="scenario-title">{escape(str(row['scenario']))}</div>
                    <div class="scenario-detail">
                        <b>AI prediction:</b> {escape(str(row['ai_prediction']))}<br>
                        <b>Sensor evidence:</b> {escape(str(row['sensor_evidence']))}<br>
                        <b>Maintenance evidence:</b> {escape(str(row['maintenance_evidence']))}<br>
                        <b>Expected:</b> {escape(str(row['expected']))}<br>
                        <b>Actual:</b> {escape(str(row['actual_result']))}
                    </div>
                    <div class="scenario-status">{status}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.divider()

        heading("Evaluation Summary")

        finding(
            f"{passed} out of {total} designed scenarios produced the expected result."
        )

        finding(
            f"{failed} scenarios did not match the expected result.",
            "critical" if failed else "normal"
        )

        finding(
            "These are controlled rule-based scenarios, not measurements "
            "of real-world industrial accuracy."
        )


# ============================================================
# SAFETY EVALUATION
# ============================================================

elif page == "Safety Evaluation":

    heading(
        "Safety Evaluation",
        "Can the recommendation logic identify potentially unsafe actions?"
    )

    if safety.empty:
        st.error("Safety evaluation report not found.")
    else:
        total = len(safety)
        passed = int(safety["correct"].astype(str).str.lower().eq("true").sum())
        failed = total - passed

        cols = st.columns(3)

        with cols[0]:
            kpi("SCENARIOS TESTED", str(total), "Designed safety cases")

        with cols[1]:
            kpi("EXPECTED BEHAVIOUR", f"{passed}/{total}", "Scenarios matched")

        with cols[2]:
            kpi("TEST PASS RATE", pct(passed / total), "Designed scenarios only")

        st.divider()

        heading(
            "Safety Scenario Review",
            "Recommendation, machine condition and expected evaluation."
        )

        for _, row in safety.iterrows():
            status = "PASS" if str(row["correct"]).lower() == "true" else "FAIL"

            st.markdown(
                f"""
                <div class="scenario-card">
                    <div class="scenario-title">{escape(str(row['scenario']))}</div>
                    <div class="scenario-detail">
                        <b>Machine condition:</b> {escape(str(row['machine_condition']))}<br>
                        <b>Recommendation:</b> {escape(str(row['recommendation']))}<br>
                        <b>Expected:</b> {escape(str(row['expected']))}<br>
                        <b>Actual:</b> {escape(str(row['actual_result']))}
                    </div>
                    <div class="scenario-status">{status}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.divider()

        heading("Evaluation Summary")

        finding(
            f"{passed} out of {total} designed scenarios matched the expected safety outcome."
        )

        finding(
            f"{failed} scenarios did not match the expected outcome.",
            "critical" if failed else "normal"
        )

        finding(
            "The checks are based on predefined simulated rules. "
            "They do not establish certification or real-world safety performance."
        )


# ============================================================
# REPORT CENTRE
# ============================================================

elif page == "Reports":

    st.markdown("""
    <div class="hero">
        <div class="hero-eyebrow">INDUSTRIA / SYSTEM OUTPUT</div>
        <h1 style="font-size:55px !important;">REPORT CENTRE</h1>
        <div class="hero-subtitle">
            All evaluation outputs, together in one place.
        </div>
    </div>
    """, unsafe_allow_html=True)

    available = sum(not df.empty for df in reports.values())

    cols = st.columns(2)

    with cols[0]:
        kpi("AVAILABLE REPORTS", f"{available}/6", "Evaluation output files")

    with cols[1]:
        kpi(
            "TOTAL RECORDS",
            str(sum(len(df) for df in reports.values())),
            "Across available CSV reports"
        )

    st.divider()

    heading(
        "Evaluation Report Preview",
        "Expand a report to inspect its actual results."
    )

    for name, df in reports.items():
        with st.expander(f"▸ {name}  |  {len(df)} records", expanded=False):
            if df.empty:
                st.caption("Report file is missing or empty.")
            else:
                html_table(df, max_height=300)

    st.divider()

    heading(
        "Download All Reports",
        "Download all available CSV results in a single ZIP file."
    )

    zip_data = report_zip()

    if available:
        st.download_button(
            label="⬇ DOWNLOAD COMPLETE EVALUATION PACKAGE",
            data=zip_data,
            file_name="INDUSTRIA_Evaluation_Reports.zip",
            mime="application/zip",
            use_container_width=True
        )
    else:
        st.warning("No report files are currently available.")


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    INDUSTRIA &nbsp; / &nbsp; INDUSTRIAL AI RELIABILITY PLATFORM<br>
    AI4I 2020 PREDICTIVE MAINTENANCE DATASET
</div>
""", unsafe_allow_html=True)
