
import streamlit as st, pandas as pd, plotly.express as px
from utils import load_csv, metric_card

def render(data_dir:str):
    st.header("🧾 Validación RIPS–FEV")
    st.caption("Res. 2275/2023 · 1884/2024 (estructura mínima y coherencia)")
    af = load_csv(f"{data_dir}/RIPS_AF_facturas.csv")
    ac = load_csv(f"{data_dir}/RIPS_AC_consultas.csv")
    us = load_csv(f"{data_dir}/RIPS_US_usuarios.csv")
    c1,c2,c3,c4 = st.columns(4)
    metric_card(c1, "Facturas (AF)", len(af))
    metric_card(c2, "Consultas (AC)", len(ac))
    metric_card(c3, "Usuarios (US)", len(us))
    metric_card(c4, "EPS distintas", af["eps"].nunique())
    missing_cups = ac["cups"].isna().sum()
    dup_fact = af["num_factura"].duplicated().sum()
    ac_af = ac.merge(af[["num_factura","fecha_fact"]], on="num_factura", how="left")
    incoher_time = (pd.to_datetime(ac_af["fecha_servicio"]) > pd.to_datetime(ac_af["fecha_fact"])).sum()
    st.subheader("Resultados de validación")
    st.write(pd.DataFrame({"Regla":["CUPS no informado","Factura duplicada","Fecha servicio > factura"],"Conteo":[missing_cups,dup_fact,int(incoher_time)]}))
    st.subheader("Distribución por EPS")
    eps_counts = af["eps"].value_counts().reset_index(); eps_counts.columns=["EPS","Cantidad"]
    fig = px.bar(eps_counts, x="EPS", y="Cantidad", color="EPS")
    st.plotly_chart(fig, use_container_width=True)
