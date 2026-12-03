from pathlib import Path

import streamlit as st


CSS_FILE = Path(__file__).resolve().parent.parent / "assets" / "styles.css"


def load_styles() -> None:
    css = CSS_FILE.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
