from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

# Find project folder
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "Dataset" / "messi_data_cleaning.xlsx"


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    data = pd.read_excel(path)
    for col in ("Goals", "Shots", "Match_Rating"):
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")
    return data


df = load_data(file_path)

# Sidebar filters (apply before KPIs and charts)
st.sidebar.header("Dashboard Filters")
competitions = sorted(df["Competition"].dropna().unique())
selected_competition = st.sidebar.selectbox(
    "Select Competition",
    ["All"] + competitions,
)

filtered_df = (
    df if selected_competition == "All"
    else df[df["Competition"] == selected_competition]
)

st.success("Dataset loaded successfully!")

st.subheader("Dataset Preview")
st.dataframe(filtered_df.head(), alt="Preview of filtered Messi match dataset")

# Key Performance Indicators
st.subheader("Key Performance Indicators")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Matches", len(filtered_df))

with col2:
    total_goals = filtered_df["Goals"].sum()
    st.metric("Total Goals", int(total_goals) if pd.notna(total_goals) else 0)

with col3:
    average_rating = filtered_df["Match_Rating"].mean()
    st.metric(
        "Average Rating",
        round(float(average_rating), 2) if pd.notna(average_rating) else "N/A",
    )

# Goals Distribution chart
st.subheader("Goals Distribution")
fig, ax = plt.subplots()
sns.histplot(
    data=filtered_df.dropna(subset=["Goals"]),
    x="Goals",
    bins=10,
    kde=True,
    ax=ax,
)
ax.set_title("Distribution of Goals")
st.pyplot(fig, alt="Histogram showing the distribution of goals per match")
plt.close(fig)

# Match Results chart
st.subheader("Match Results")
result_counts = filtered_df["Result"].value_counts()
fig, ax = plt.subplots()
result_counts.plot(kind="bar", ax=ax)
ax.set_xlabel("Match Result")
ax.set_ylabel("Number of Matches")
ax.set_title("Win, Loss and Draw Distribution")
st.pyplot(fig, alt="Bar chart of win, loss, and draw counts")
plt.close(fig)

# Shots vs Goals chart
st.subheader("Shots vs Goals Analysis")
fig, ax = plt.subplots()
sns.scatterplot(
    data=filtered_df.dropna(subset=["Shots", "Goals"]),
    x="Shots",
    y="Goals",
    hue="Result",
    ax=ax,
)
ax.set_title("Relationship Between Shots and Goals")
st.pyplot(fig, alt="Scatter plot of shots versus goals colored by match result")
plt.close(fig)

st.write("Goals Data Type:", filtered_df["Goals"].dtype)
st.write("Missing Goals:", int(filtered_df["Goals"].isna().sum()))
#python -m streamlit run Dashboard/app.py
