import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Climate Action System", layout="wide")

st.title("🌍 Climate Action Super System")
st.markdown("### Google Agentic AI Capstone Project")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("CO₂ Reduced", "12,542 kg", "1,258 kg today")
with col2:
    st.metric("Active Users", "1,247", "28 new today")
with col3:
    st.metric("Policy Letters", "156", "5 sent today")
with col4:
    st.metric("Community Impact", "89%", "↑ 12%")

st.success("✅ All 4 AI Agents: Carbon Tracker, Offset Manager, Policy Advocate, Community Coordinator")