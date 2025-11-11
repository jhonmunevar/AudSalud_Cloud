
import streamlit as st, pandas as pd, plotly.express as px
from utils import load_csv
def render(data_dir:str):
    st.header("💼 Contratos & Glosas")
    st.caption("Dec. 441/2022 · Res. 2806/2022 (contratación y tarifario)")
    af = load_csv(f"{data_dir}/RIPS_AF_facturas.csv")[["num_factura","eps","ips"]]
    ac = load_csv(f"{data_dir}/RIPS_AC_consultas.csv")
    contracts = load_csv(f"{data_dir}/CONTRATOS_EPS_IPS.csv")
    tarif = load_csv(f"{data_dir}/TARIFARIO_2806_SIMPLIFICADO.csv")
    df = ac.merge(af, on="num_factura", how="left").merge(contracts, on=["eps","ips","cups"], how="left").merge(tarif[["cups","valor_max_ref"]], on="cups", how="left")
    df["glosa_no_contrato"] = df["precio_unitario"].isna()
    df["glosa_aut"] = (df["requiere_autorizacion"]==1) & (df["autorizado"]==0)
    df["precio_unitario"] = pd.to_numeric(df["precio_unitario"], errors="coerce")
    df["valor_max_ref"] = pd.to_numeric(df["valor_max_ref"], errors="coerce")
    df["valor_reconocido"] = df[["precio_unitario","valor_max_ref"]].min(axis=1)
    res = df.groupby("eps")[["glosa_no_contrato","glosa_aut","valor_reconocido"]].sum().reset_index()
    st.subheader("Resumen por EPS"); st.dataframe(res)
    st.subheader("Glosas por EPS"); fig = px.bar(res, x="eps", y=["glosa_no_contrato","glosa_aut"], barmode="group"); st.plotly_chart(fig, use_container_width=True)
    st.subheader("Valor reconocido simulado"); fig2 = px.bar(res, x="eps", y="valor_reconocido"); st.plotly_chart(fig2, use_container_width=True)
