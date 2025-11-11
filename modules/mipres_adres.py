
import streamlit as st, pandas as pd, plotly.express as px
from utils import load_csv
def render(data_dir:str):
    st.header("💊 MIPRES–ADRES")
    st.caption("Res. 740/2024 · 1885/2018 (prescripción, suministro y recobro)")
    mip = load_csv(f"{data_dir}/MIPRES_prescripciones.csv")
    adr = load_csv(f"{data_dir}/ADRES_recobros.csv")
    flujo = mip.merge(adr, on="id_prescripcion", how="left", indicator=True)
    flujo["_estado_recobro"] = flujo["_merge"].map({"both":"Con Recobro","left_only":"Sin Recobro"})
    counts = flujo["_estado_recobro"].value_counts().reset_index(); counts.columns=["Estado","Cantidad"]
    st.subheader("Resumen de flujo"); st.dataframe(counts)
    fig = px.pie(counts, names="Estado", values="Cantidad", title="Proporción Prescripciones con/sin Recobro"); st.plotly_chart(fig, use_container_width=True)
    st.subheader("Detalle (primeras 20 filas)"); st.dataframe(flujo.head(20))
