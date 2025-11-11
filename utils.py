from io import BytesIO
import pandas as pd
import streamlit as st
@st.cache_data
def load_csv(path): return pd.read_csv(path)
def metric_card(col, label, value, help_text=None):
    with col: st.metric(label, value, help=help_text if help_text else None)
def export_excel(df, name_prefix):
    """
    Exporta un DataFrame de pandas como Excel con botón de descarga.
    """
    bio = BytesIO()
    df.to_excel(bio, index=False, engine="openpyxl")
    st.download_button(
        label="📤 Exportar a Excel",
        data=bio.getvalue(),
        file_name=f"{name_prefix}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )