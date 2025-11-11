
import streamlit as st, yaml
from yaml import SafeLoader

st.set_page_config(page_title="AudSalud Cloud — Demo", layout="wide")

# Load users
with open("users.yaml","r",encoding="utf-8") as f:
    cfg = yaml.load(f, Loader=SafeLoader)

def login():
    st.title("🩺 AudSalud Cloud")
    st.caption("Demo SaaS — Validación RIPS–FEV · Contratos & Glosas · MIPRES–ADRES · KPIs · Habilitación")
    st.divider()
    u = st.text_input("Usuario")
    p = st.text_input("Contraseña", type="password")
    if st.button("Ingresar", use_container_width=True):
        for user in cfg["users"]:
            if user["username"]==u and user["password"]==p:
                st.session_state["user"]=user
                st.rerun()
        st.error("Usuario o contraseña inválidos")

if "user" not in st.session_state:
    login(); st.stop()

user = st.session_state["user"]
st.sidebar.success(f"Conectado: {user['username']} · Rol: {user['role']}")
if st.sidebar.button("Cerrar sesión"): st.session_state.clear(); st.rerun()

role = user["role"]
menu_all = ["Inicio","Validación RIPS","Contratos & Glosas","MIPRES–ADRES","KPIs Ejecutivos","Seguridad del Paciente","Motor de Validaciones"]
role_perms = {
    "Administrador": menu_all + ["Configuración"],
    "EPS": ["Inicio","Validación RIPS","Contratos & Glosas","KPIs Ejecutivos"],
    "IPS": ["Inicio","Validación RIPS","MIPRES–ADRES","Seguridad del Paciente","KPIs Ejecutivos"],
    "Auditor": ["Inicio","Validación RIPS","KPIs Ejecutivos"]
}
allowed = role_perms.get(role,["Inicio"])
choice = st.sidebar.radio("Módulos", allowed, index=0)

from modules import validacion_rips, contratos_glosas, mipres_adres, kpis, seguridad_paciente, config as cfgmod,  motor_validaciones

if choice=="Inicio":
    st.title("🏠 Inicio")
    st.write("""Bienvenido a **AudSalud Cloud** — plataforma de auditoría clínica y financiera con cumplimiento MSPS 2018–2025.
- Validación RIPS–FEV (Res. 2275/2023, 1884/2024)
- Contratos & Glosas (Dec. 441/2022) + Simulación (Res. 2806/2022)
- MIPRES–ADRES (Res. 740/2024, 1885/2018)
- KPIs (TeleAudit/BPO)
- Seguridad del Paciente & Habilitación (Res. 3100/2019, 544/2023, 2438/2018)""")
elif choice=="Validación RIPS":
    validacion_rips.render(data_dir="data")
elif choice=="Contratos & Glosas":
    contratos_glosas.render(data_dir="data")
elif choice=="MIPRES–ADRES":
    mipres_adres.render(data_dir="data")
elif choice=="KPIs Ejecutivos":
    kpis.render(data_dir="data")
elif choice=="Seguridad del Paciente":
    seguridad_paciente.render(data_dir="data")
elif choice=="Configuración":
    cfgmod.render(data_dir="data")
elif choice=="Motor de Validaciones":
    motor_validaciones.render(data_dir="data")
