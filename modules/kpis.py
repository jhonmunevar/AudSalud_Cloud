
import streamlit as st, pandas as pd, plotly.express as px
from utils import load_csv
def render(data_dir:str):
    st.header("📊 KPIs Ejecutivos")
    st.caption("Indicadores de TeleAudit/BPO · Res. 497/2021 · 2654/2019")
    af = load_csv(f"{data_dir}/RIPS_AF_facturas.csv")
    ac = load_csv(f"{data_dir}/RIPS_AC_consultas.csv")
    contracts = load_csv(f"{data_dir}/CONTRATOS_EPS_IPS.csv")[["eps","ips","cups","requiere_autorizacion"]]
    df = ac.merge(af[["num_factura","eps","ips"]], on="num_factura", how="left").merge(contracts, on=["eps","ips","cups"], how="left")
    subset = df[df["requiere_autorizacion"]==1].copy()
    kpi = subset.groupby(["eps","ips"]).agg(pct_autorizado=("autorizado", lambda x: (x==1).mean()*100), total_servicios=("autorizado","count")).reset_index()
    st.subheader("Autorización requerida — % cumplida"); st.dataframe(kpi)
    fig = px.bar(kpi, x="eps", y="pct_autorizado", color="ips", barmode="group", title="% Servicios Autorizados por EPS/IPS"); st.plotly_chart(fig, use_container_width=True)
    ticket = af.groupby(["eps","ips"])["valor_total"].mean().reset_index(); st.subheader("Ticket medio por factura (promedio)"); st.dataframe(ticket)
