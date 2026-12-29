
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Social Media Analytics",
    page_icon="📊",
    layout="wide"
)

# Load Dataset
df = pd.read_csv("social_media_data.csv")

# Dashboard Title
st.title("📊 Social Media Analytics Dashboard")
st.markdown("### Social Media Performance & User Insights")

st.success("Dashboard Data Loaded Successfully!")

# KPI Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Users", df['user_id'].nunique())
col2.metric("Total Posts", df['post_id'].nunique())
col3.metric("Total Likes", f"{df['likes'].sum():,}")
col4.metric("Total Comments", f"{df['comments'].sum():,}")

col5, col6, col7 = st.columns(3)

col5.metric("Total Shares", f"{df['shares'].sum():,}")
col6.metric("Avg Engagement", round(df['engagement_rate'].mean(), 2))
col7.metric("Countries", df['country'].nunique())

st.divider()

st.header("📈 Post Performance Analysis")

col1, col2 = st.columns(2)

# Engagement by Post Type
with col1:
    post_engagement = df.groupby(
        'post_type', as_index=False
    )['engagement_rate'].mean()

    fig1 = px.bar(
        post_engagement,
        x='post_type',
        y='engagement_rate',
        color='post_type',
        title='Average Engagement by Post Type'
    )

    st.plotly_chart(fig1, use_container_width=True)

# Likes by Category
with col2:
    category_likes = df.groupby(
        'post_category', as_index=False
    )['likes'].mean()

    fig2 = px.bar(
        category_likes,
        x='post_category',
        y='likes',
        color='post_category',
        title='Average Likes by Category'
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.header("🌍 User Insights")

col3, col4 = st.columns(2)

# Country Engagement
with col3:
    country_data = df.groupby(
        'country', as_index=False
    )['engagement_rate'].mean()

    fig3 = px.bar(
        country_data,
        x='country',
        y='engagement_rate',
        title='Country-wise Engagement'
    )

    st.plotly_chart(fig3, use_container_width=True)

# Device Analysis
with col4:
    device_data = df.groupby(
        'device_type', as_index=False
    )['engagement_rate'].mean()

    fig4 = px.pie(
        device_data,
        names='device_type',
        values='engagement_rate',
        title='Device-wise Engagement'
    )

    st.plotly_chart(fig4, use_container_width=True)

st.divider()

st.header("🎛️ Interactive Filters")

col1, col2, col3 = st.columns(3)

with col1:
    selected_country = st.selectbox(
        "Select Country",
        ["All"] + sorted(df['country'].dropna().unique().tolist())
    )

with col2:
    selected_post = st.selectbox(
        "Select Post Type",
        ["All"] + sorted(df['post_type'].dropna().unique().tolist())
    )

with col3:
    selected_device = st.selectbox(
        "Select Device",
        ["All"] + sorted(df['device_type'].dropna().unique().tolist())
    )

filtered_df = df.copy()

if selected_country != "All":
    filtered_df = filtered_df[
        filtered_df['country'] == selected_country
    ]

if selected_post != "All":
    filtered_df = filtered_df[
        filtered_df['post_type'] == selected_post
    ]

if selected_device != "All":
    filtered_df = filtered_df[
        filtered_df['device_type'] == selected_device
    ]

st.subheader("Filtered Dataset Results")

st.metric("Filtered Posts", len(filtered_df))

st.dataframe(filtered_df, use_container_width=True)

# Professional Dark Theme CSS

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}

h1 {
    color: #38BDF8;
}

h2, h3 {
    color: #A78BFA;
}

.stSelectbox {
    background-color: #1E293B;
}

</style>
""", unsafe_allow_html=True)

st.caption("Developed using Python, Pandas, Streamlit & Plotly")
