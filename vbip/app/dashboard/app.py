"""
Streamlit dashboard for real-time monitoring.

Provides a web-based UI for:
    - Live video feed with annotations
    - Active tracks and risk levels
    - Analytics charts (FPS, detections, risk distribution)
    - Event log
    - Session management

Run: ``streamlit run app/dashboard/app.py``
"""

from __future__ import annotations

# TODO: [Part 2] Implement Streamlit dashboard
# import streamlit as st
# import plotly.express as px
# import plotly.graph_objects as go

# def main():
#     st.set_page_config(
#         page_title="VBIP — Behavior Analysis Dashboard",
#         page_icon="🔍",
#         layout="wide",
#         initial_sidebar_state="expanded",
#     )
#
#     st.title("🔍 VBIP — Behavior Analysis Dashboard")
#
#     # Sidebar
#     with st.sidebar:
#         st.header("⚙️ Configuration")
#         # TODO: Video source selector
#         # TODO: Pipeline controls (start/stop/pause)
#         # TODO: Risk threshold sliders
#
#     # Main layout
#     col1, col2 = st.columns([2, 1])
#
#     with col1:
#         st.subheader("📹 Live Feed")
#         # TODO: Video stream display
#
#     with col2:
#         st.subheader("⚠️ Active Alerts")
#         # TODO: Real-time risk level cards
#
#     # Analytics
#     st.subheader("📊 Analytics")
#     # TODO: FPS chart
#     # TODO: Risk distribution pie chart
#     # TODO: Detection count time series
#
#     # Event log
#     st.subheader("📝 Event Log")
#     # TODO: Scrollable event table
#
# if __name__ == "__main__":
#     main()
