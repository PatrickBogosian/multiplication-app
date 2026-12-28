"""Teaching Multiplication by Anna Garayan, a Streamlit app.

The whole app (lessons, times table and quiz) lives in index.html.
This file shows that page full screen inside Streamlit.
"""
from pathlib import Path

import streamlit as st

TITLE = "Teaching Multiplication by Anna Garayan"
PAGE = Path(__file__).parent / "index.html"

st.set_page_config(page_title=TITLE, page_icon="🍎", layout="wide")

# Hide Streamlit's own top bar and let the app fill the window. The 50px strip at
# the bottom keeps Streamlit's badge from covering the quiz buttons.
st.html(
    """
    <style>
      header[data-testid="stHeader"] { display: none; }
      .stApp { overflow: hidden; background: #fff; }
      iframe[data-testid="stIFrame"] {
        position: fixed; top: 0; left: 0; z-index: 10;
        width: 100vw; border: 0;
        height: calc(100vh - 50px); height: calc(100dvh - 50px);
      }
    </style>
    """
)

st.iframe(PAGE, height=800, alt=TITLE)
