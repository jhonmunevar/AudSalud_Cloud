
import streamlit as st, pandas as pd, plotly.express as px
from utils import load_csv
def render(data_dir:str):
    st.header("🧠 Seguridad del Paciente & Habilitación")
    st.caption("Res. 3100/2019 · 544/2023 · 2438/2018")
    stds = pd.DataFrame([("HAB-1","Gestión de medicamentos",0.92),("HAB-2","Talento humano y RETHUS",0.85),("HAB-3","Infraestructura y dotación",0.78),("HAB-4","Historia Clínica y RIPS",0.88)], columns=["codigo","nombre","cumplimiento"])
    stds["semaforo"] = pd.cut(stds["cumplimiento"], bins=[0,0.8,0.9,1.0], labels=["ROJO","AMARILLO","VERDE"], include_lowest=True)
    st.subheader("Semáforo de cumplimiento"); st.dataframe(stds)
    ac = load_csv(f"{data_dir}/RIPS_AC_consultas.csv"); ev = ac.groupby("dx_principal").size().reset_index(name="eventos")
    fig = px.bar(ev, x="dx_principal", y="eventos", title="Concentración de eventos por diagnóstico (proxy)"); st.plotly_chart(fig, use_container_width=True)
