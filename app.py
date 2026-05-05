import streamlit as st
import preprocessor
import helper
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# Load data
df = preprocessor.preprocess()

st.title("🏅 Olympics Data Analysis Dashboard")

# Sidebar Menu
menu = st.sidebar.radio(
    "Select Analysis",
    ["Medal Tally", "Overall Analysis", "Athlete Analysis", "Country Analysis"]
)

# ---------------- Medal Tally ----------------
if menu == "Medal Tally":
    st.header("Medal Tally")

    years = df['Year'].dropna().unique().tolist()
    years.sort()
    years.insert(0, 'Overall')

    countries = df['region'].dropna().unique().tolist()
    countries.sort()
    countries.insert(0, 'Overall')

    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_country = st.sidebar.selectbox("Select Country", countries)

    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
    st.dataframe(medal_tally.head(20))

    st.subheader("Top 10 Countries")
    fig = px.bar(medal_tally.head(10), x='region', y='Medal')
    st.plotly_chart(fig)

# ---------------- Overall Analysis ----------------
elif menu == "Overall Analysis":
    st.header("Overall Analysis")

    editions, countries_count, events, athletes = helper.overall_stats(df)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Editions", editions)
    col2.metric("Countries", countries_count)
    col3.metric("Events", events)
    col4.metric("Athletes", athletes)

    st.subheader("Nations Over Time")
    nations_df = helper.nations_over_time(df)
    fig = px.line(nations_df, x='Year', y='No of Countries')
    st.plotly_chart(fig)

# ---------------- Athlete Analysis ----------------
elif menu == "Athlete Analysis":
    st.header("Athlete Analysis")

    st.subheader("Age Distribution")
    age_df = helper.age_distribution(df)
    fig = px.histogram(age_df, x='Age')
    st.plotly_chart(fig)

    st.subheader("Men vs Women Participation")
    gender_df = helper.men_vs_women(df)
    fig = px.line(gender_df, x='Year', y='Count', color='Sex')
    st.plotly_chart(fig)

    st.subheader("Top Athletes")
    top = helper.top_athletes(df)
    fig = px.bar(top, x='Name', y='Medals')
    st.plotly_chart(fig)

# ---------------- Country Analysis ----------------
elif menu == "Country Analysis":
    st.header("Country-wise Analysis")

    country = st.selectbox("Select Country", df['region'].dropna().unique())
    country_df = helper.country_yearly_medal(df, country)

    fig = px.line(country_df, x='Year', y='Medal')
    st.plotly_chart(fig)

    st.subheader("Sports Heatmap")
    heatmap_df = helper.heatmap_data(df)

    fig, ax = plt.subplots(figsize=(10,8))
    sns.heatmap(heatmap_df)
    st.pyplot(fig)