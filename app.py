import streamlit as st

from src.config import get_mode
from src.runtime import OcrError, runtime_info

st.set_page_config(page_title="DocShield · Sansür stüdyosu", layout="wide")
st.title("DocShield")
st.caption("Hassas bilgileri paylaşmadan önce inceleyin ve sansürleyin.")
st.info("Demo" if get_mode() == "demo" else "Yerel")
if st.button("OCR ortamını kontrol et"):
    try:
        st.success(f"Tesseract {runtime_info()['version']} · tur + eng")
    except OcrError as error:
        st.warning(str(error))
