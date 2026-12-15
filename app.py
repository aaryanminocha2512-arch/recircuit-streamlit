import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="ReCircuit E-Waste Assistant", page_icon="♻️", layout="centered")

# Hide Streamlit's default menu/footer so only the app shows
st.markdown(
    """
    <style>
    #MainMenu, footer, header {visibility: hidden;}
    .block-container {padding-top: 0.5rem; padding-bottom: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=1800, scrolling=True)
