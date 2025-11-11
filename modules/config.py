
import streamlit as st, yaml
from yaml import SafeLoader
def render(data_dir:str):
    st.header("⚙️ Configuración (Administración)")
    with open("users.yaml","r",encoding="utf-8") as f:
        conf = yaml.load(f, Loader=SafeLoader)
    st.subheader("Usuarios actuales"); st.dataframe(conf["users"])
    st.subheader("Agregar usuario")
    with st.form("new_user"):
        u = st.text_input("Usuario"); p = st.text_input("Contraseña"); r = st.selectbox("Rol", ["Administrador","EPS","IPS","Auditor"])
        if st.form_submit_button("Agregar"):
            conf["users"].append({"username":u,"password":p,"role":r})
            with open("users.yaml","w",encoding="utf-8") as fw: yaml.dump(conf, fw, allow_unicode=True)
            st.success("Usuario agregado. Reinicia la app para ver cambios.")
