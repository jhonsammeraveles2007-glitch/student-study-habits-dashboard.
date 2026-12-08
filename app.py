import io
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Student Study Habits and Academic Performance", page_icon="📚", layout="wide")

st.markdown("""
<style>
.stApp {background:#F7F9FC;color:#1F2937}
[data-testid="stSidebar"] {background:#FFFFFF;border-right:1px solid #E5EAF1}
.block-container {padding-top:1.4rem;padding-bottom:2rem}
.header {background:#FFFFFF;border:1px solid #E5EAF1;border-radius:14px;padding:1.3rem 1.5rem;margin-bottom:1rem}
.header h1 {color:#163B65;margin:0;font-size:1.85rem}
.header p {color:#64748B;margin:.4rem 0 0}
[data-testid="stMetric"] {background:#FFFFFF;border:1px solid #E5EAF1;padding:1rem;border-radius:12px}
h2,h3 {color:#163B65}
</style>
""", unsafe_allow_html=True)

NUMERIC = [
    "age", "study_hours_per_day", "social_media_hours", "netflix_hours",
    "attendance_percentage", "sleep_hours", "exercise_frequency",
    "mental_health_rating", "exam_score"
]
CATEGORICAL = [
    "gender", "part_time_job", "diet_quality",
    "parental_education_level", "internet_quality", "extracurricular_participation"
]
REQUIRED = NUMERIC + CATEGORICAL

st.markdown("""
<div class="header">
<h1>Student Study Habits and Academic Performance Dashboard</h1>
<p>Interactive analysis of study routines, lifestyle habits, and academic results</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.header("Dashboard Controls")
st.sidebar.write("Upload the Kaggle CSV file. You may also save it beside app.py as student_habits_performance.csv.")
uploaded = st.sidebar.file_uploader("Upload student_habits_performance.csv", type=["csv"])

@st.cache_data
def read_csv(data):
    return pd.read_csv(io.BytesIO(data))

def clean_dataset(source):
    df = source.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    # Keep the required analysis fields plus student_id when supplied.
    keep = (["student_id"] if "student_id" in df.columns else []) + REQUIRED
    df = df[keep].copy()
    original_rows = len(df)

    for col in CATEGORICAL:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace("", pd.NA)

    for col in NUMERIC:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    duplicates = int(df.duplicated().sum())
    df = df.drop_duplicates()

    before_missing = len(df)
    df = df.dropna(subset=REQUIRED)
    missing_removed = before_missing - len(df)

    # Validity checks based on the units/scale described by the dataset.
    valid = (
        df["age"].between(10, 100)
        & df["study_hours_per_day"].between(0, 24)
        & df["social_media_hours"].between(0, 24)
        & df["netflix_hours"].between(0, 24)
        & df["attendance_percentage"].between(0, 100)
        & df["sleep_hours"].between(0, 24)
        & df["exercise_frequency"].between(0, 7)
        & df["mental_health_rating"].between(1, 10)
        & df["exam_score"].between(0, 100)
    )
    invalid_removed = int((~valid).sum())
    df = df.loc[valid].copy()

    cleaning = {
        "Original rows": original_rows,
        "Exact duplicate rows removed": duplicates,
        "Rows removed for missing required values": missing_removed,
        "Rows removed for invalid/out-of-range values": invalid_removed,
        "Final usable rows": len(df)
    }
    return df, cleaning

try:
    if uploaded:
        raw = read_csv(uploaded.getvalue())
        source_label = uploaded.name
    else:
        try:
            raw = pd.read_csv("student_habits_performance.csv")
            source_label = "student_habits_performance.csv (local file)"
        except FileNotFoundError:
            st.info("Upload the Kaggle CSV using the sidebar to display the dashboard.")
            st.markdown("[Open the Kaggle dataset](https://www.kaggle.com/datasets/jayaantanaath/student-habits-vs-academic-performance)")
            st.stop()
    df, cleaning_log = clean_dataset(raw)
except Exception as e:
    st.error(f"Data preparation error: {e}")
    st.stop()

if df.empty:
    st.error("No valid records remain after cleaning. Please check your CSV.")
    st.stop()

st.sidebar.subheader("Interactive Filters")
def options_for(col):
    return sorted(df[col].dropna().astype(str).unique().tolist())

gender_sel = st.sidebar.multiselect("Gender", options_for("gender"), default=options_for("gender"))
job_sel = st.sidebar.multiselect("Part-time job", options_for("part_time_job"), default=options_for("part_time_job"))
diet_sel = st.sidebar.multiselect("Diet quality", options_for("diet_quality"), default=options_for("diet_quality"))
education_sel = st.sidebar.multiselect(
    "Parental education", options_for("parental_education_level"),
    default=options_for("parental_education_level")
)

f = df[
    df["gender"].astype(str).isin(gender_sel)
    & df["part_time_job"].astype(str).isin(job_sel)
    & df["diet_quality"].astype(str).isin(diet_sel)
    & df["parental_education_level"].astype(str).isin(education_sel)
].copy()

if f.empty:
    st.warning("No students match these filters. Change or clear a filter.")
    st.stop()

st.subheader("Academic Performance Overview")
a,b,c,d = st.columns(4)
a.metric("Total Students", f"{len(f):,}")
b.metric("Average Exam Score", f"{f.exam_score.mean():.1f} / 100")
c.metric("Average Study Time", f"{f.study_hours_per_day.mean():.1f} hrs/day")
d.metric("Average Attendance", f"{f.attendance_percentage.mean():.1f}%")

with st.expander("Project analytical questions"):
    st.markdown("""
    1. How is daily study time associated with students' exam scores?
    2. How are sleep duration and screen time related to academic performance?
    3. Do average exam scores differ across student lifestyle or demographic groups?
    4. Which numerical habits and academic measures have the strongest correlations?
    """)

# 1. Study hours vs exam score
left, right = st.columns(2)
with left:
    st.subheader("1. Study Hours and Exam Scores")
    fig = px.scatter(
        f, x="study_hours_per_day", y="exam_score",
        color="gender", trendline="ols",
        labels={"study_hours_per_day":"Study hours per day","exam_score":"Exam score (0–100)"},
        color_discrete_sequence=["#3478C8","#18A6A6","#8B7BD8"],
        hover_data=["age","attendance_percentage","sleep_hours"]
    )
    fig.update_layout(height=370, legend_title="Gender")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Scatter plot shows the relationship between two numerical variables. The trendline summarizes the overall linear pattern.")

# 2. Average exam score by study time group
with right:
    st.subheader("2. Average Exam Score by Study-Time Group")
    f["study_time_group"] = pd.cut(
        f["study_hours_per_day"],
        bins=[-0.01,2,4,6,8,24],
        labels=["0–2 hrs","2–4 hrs","4–6 hrs","6–8 hrs","8+ hrs"],
        include_lowest=True
    )
    group = f.groupby("study_time_group", observed=False, as_index=False)["exam_score"].mean()
    fig = px.bar(
        group, x="study_time_group", y="exam_score",
        color_discrete_sequence=["#3478C8"], text_auto=".1f"
    )
    fig.update_layout(height=370, xaxis_title="Daily study-time group", yaxis_title="Average exam score (0–100)")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Study time is grouped to compare average exam scores across ordered study-hour ranges.")

# 3. Sleep and exam score distribution
left, right = st.columns(2)
with left:
    st.subheader("3. Exam Score by Sleep Duration")
    f["sleep_group"] = pd.cut(
        f["sleep_hours"], bins=[0,5,7,9,24],
        labels=["Under 5 hrs","5–7 hrs","7–9 hrs","Over 9 hrs"],
        include_lowest=True
    )
    fig = px.box(
        f, x="sleep_group", y="exam_score", color="sleep_group",
        color_discrete_sequence=["#3478C8","#18A6A6","#8B7BD8","#D69B36"],
        points="outliers"
    )
    fig.update_layout(height=370, showlegend=False, xaxis_title="Sleep duration", yaxis_title="Exam score (0–100)")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Box plots compare score medians, spread, and possible outliers across sleep-duration groups.")

with right:
    st.subheader("4. Exam Score Distribution")
    fig = px.histogram(
        f, x="exam_score", nbins=20, marginal="box",
        color_discrete_sequence=["#3478C8"]
    )
    fig.update_layout(height=370, xaxis_title="Exam score (0–100)", yaxis_title="Number of students")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Histogram shows how frequently exam scores occur; the box plot summarizes the distribution.")

# 5. Correlation heatmap
st.subheader("5. Numerical Correlation Heatmap")
corr_cols = [
    "study_hours_per_day", "social_media_hours", "netflix_hours",
    "attendance_percentage", "sleep_hours", "exercise_frequency",
    "mental_health_rating", "exam_score"
]
corr = f[corr_cols].corr(method="pearson")
pretty = [
    "Study hours","Social media hours","Netflix hours","Attendance %",
    "Sleep hours","Exercise frequency","Mental health rating","Exam score"
]
fig = go.Figure(data=go.Heatmap(
    z=corr.values, x=pretty, y=pretty, zmin=-1, zmax=1, zmid=0,
    colorscale=[[0,"#2864B4"],[0.5,"#FFFFFF"],[1,"#C94747"]],
    text=[[f"{v:.2f}" for v in row] for row in corr.values],
    texttemplate="%{text}", textfont={"size":11,"color":"#1F2937"},
    colorbar={"title":"Pearson r"}
))
fig.update_layout(height=560, margin=dict(l=20,r=20,t=20,b=100))
st.plotly_chart(fig, use_container_width=True)
st.caption("Only numerical variables are included. Blue indicates negative correlation, white indicates values near zero, and red indicates positive correlation. Correlation does not prove causation.")

# Additional group comparison
st.subheader("6. Average Exam Score by Diet Quality")
diet_avg = f.groupby("diet_quality", as_index=False)["exam_score"].mean().sort_values("exam_score", ascending=False)
fig = px.bar(
    diet_avg, x="diet_quality", y="exam_score",
    color_discrete_sequence=["#18A6A6"], text_auto=".1f"
)
fig.update_layout(height=330, xaxis_title="Diet quality", yaxis_title="Average exam score (0–100)")
st.plotly_chart(fig, use_container_width=True)
st.caption("Bar chart compares average exam scores across diet-quality categories.")

# Dynamic observations
st.subheader("Quick Findings from Current Filters")
best_study_group = f.groupby("study_time_group", observed=True)["exam_score"].mean()
if len(best_study_group):
    st.write(f"- Highest average score among study-time groups: **{best_study_group.idxmax()}** ({best_study_group.max():.1f}/100).")
best_corr = corr["exam_score"].drop("exam_score").sort_values(key=lambda x: x.abs(), ascending=False)
if len(best_corr):
    st.write(f"- Numerical variable with the strongest correlation magnitude with exam score: **{best_corr.index[0]}** (r = {best_corr.iloc[0]:.2f}).")
st.write(f"- Current filtered group contains **{len(f):,} students**, with an average exam score of **{f.exam_score.mean():.1f}/100**.")
st.caption("These are descriptive associations in the selected dataset, not proof that a habit causes a particular score.")

with st.expander("Data cleaning and preparation log"):
    st.table(pd.DataFrame({"Cleaning step":list(cleaning_log.keys()),"Result":list(cleaning_log.values())}))
    st.markdown("""
    - Standardized column names to lowercase and removed surrounding spaces.
    - Trimmed whitespace in categorical values.
    - Converted measurement fields to numeric values; invalid entries became missing.
    - Removed exact duplicate rows.
    - Excluded rows missing any required analysis field.
    - Checked plausible ranges: hours 0–24, attendance 0–100%, exercise frequency 0–7, mental-health rating 1–10, and exam score 0–100.
    - Did not remove valid observations solely because they appeared unusually high or low; inspect distributions before deciding whether any additional outlier treatment is justified.
    """)

with st.expander("View filtered records"):
    st.dataframe(f, use_container_width=True, hide_index=True)

st.download_button(
    "Download filtered data as CSV",
    data=f.to_csv(index=False).encode("utf-8"),
    file_name="filtered_student_study_habits.csv",
    mime="text/csv"
)

st.markdown("---")
st.caption("Dataset: Student Habits vs Academic Performance — Kaggle. Built with Python, Streamlit, Pandas, and Plotly.")
