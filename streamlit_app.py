"""Teaching Multiplication by Anna, a Streamlit app.

The whole app (lessons, times table and quiz) lives in index.html.
This file shows that page full screen inside Streamlit.
"""
from pathlib import Path

import streamlit as st

TITLE = "Teaching Multiplication by Anna"
PAGE = Path(__file__).parent / "index.html"

st.set_page_config(page_title=TITLE, page_icon="🍎", layout="wide")

# Hide Streamlit's own top bar and let the app fill the window.
st.html(
    """
    <style>
      header[data-testid="stHeader"] { display: none; }
      .stApp { overflow: hidden; }
      iframe[data-testid="stIFrame"] {
        position: fixed; inset: 0; z-index: 10;
        width: 100vw; height: 100vh; height: 100dvh; border: 0;
      }
    </style>
    """
)

st.iframe(PAGE, height=800, alt=TITLE)
