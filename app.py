import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Data Storytelling App - Titanic")

# Load dataset
df = pd.read_csv("titanic.csv")

# Remove missing values
df.dropna(inplace=True)

# Dataset preview
st.header("📌 Dataset Preview")
st.write(df.head())

st.write("Shape:", df.shape)

# EDA
st.header("📊 Exploratory Data Analysis")
st.write(df.describe())

# Chart 1
st.subheader("Survival Count")
fig1 = px.histogram(df, x="Survived", color="Survived")
st.plotly_chart(fig1)

# Chart 2
st.subheader("Age Distribution")
fig2 = px.histogram(df, x="Age")
st.plotly_chart(fig2)

# Chart 3
st.subheader("Gender vs Survival")
fig3 = px.bar(df, x="Sex", color="Survived")
st.plotly_chart(fig3)

# Chart 4
st.subheader("Class vs Survival")
fig4 = px.bar(df, x="Pclass", color="Survived")
st.plotly_chart(fig4)

# Insights
st.header("🔍 Insights")
st.write("""
- Females had higher survival rate  
- Class 1 passengers survived more  
- Younger passengers survived more  
""")

# Conclusion
st.header("✅ Conclusion")
st.write("Survival depends on gender, class, and age.")