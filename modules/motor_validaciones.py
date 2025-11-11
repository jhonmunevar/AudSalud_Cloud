import streamlit as st
import pandas as pd
from utils import load_csv, export_excel

def render(data_dir: str):
    st.header("🧠 Motor de Validaciones Normativas")
    st.caption("Ejecución automática de reglas del MSPS (RIPS, Contratos, Tarifarios, MIPRES, Habilitación)")

    # === 1. Cargar archivo maestro de reglas ===
    try:
        reglas = pd.read_csv(f"{data_dir}/VALIDACIONES_NORMATIVAS.csv")
        st.success(f"Archivo de reglas cargado correctamente: {len(reglas)} reglas detectadas.")
    except Exception as e:
        st.error(f"No se pudo cargar VALIDACIONES_NORMATIVAS.csv — {e}")
        st.stop()

    # === 2. Filtrar y mostrar reglas ===
    if st.checkbox("Mostrar solo reglas activas", True):
        reglas = reglas[reglas["activo"] == 1]

    st.subheader("📘 Reglas normativas disponibles")
    st.dataframe(
        reglas[["id_regla","modulo","campo","tipo_validacion","severidad","mensaje_error","norma"]],
        use_container_width=True,
        hide_index=True
    )

    # === 3. Ejecutar validaciones ===
    if st.button("🚀 Ejecutar Validaciones", use_container_width=True):
        st.info("Ejecutando validaciones sobre archivos RIPS...")

        try:
            af = load_csv(f"{data_dir}/RIPS_AF_facturas.csv")
            ac = load_csv(f"{data_dir}/RIPS_AC_consultas.csv")
            us = load_csv(f"{data_dir}/RIPS_US_usuarios.csv")
        except Exception as e:
            st.error(f"Error al cargar archivos RIPS: {e}")
            st.stop()

        resultados = []

        for _, r in reglas.iterrows():
            conteo = None
            try:
                # === Reglas ejemplo base ===
                if r["id_regla"] == "RIPS-AC-001":  # CUPS vacío
                    conteo = ac["cups"].isna().sum()
                elif r["id_regla"] == "RIPS-AF-001":  # Factura duplicada
                    conteo = af["num_factura"].duplicated().sum()
                elif r["id_regla"] == "RIPS-AC-003":  # Fecha servicio > fecha factura
                    df = ac.merge(af[["num_factura","fecha_fact"]], on="num_factura", how="left")
                    conteo = (pd.to_datetime(df["fecha_servicio"], errors='coerce') > 
                              pd.to_datetime(df["fecha_fact"], errors='coerce')).sum()
                elif r["id_regla"] == "RIPS-US-001":  # Sexo inválido
                    conteo = (~us["sexo"].isin(["M","F"])).sum()
                else:
                    # Si se quisiera extender, se pueden mapear más reglas aquí
                    conteo = None
            except Exception as ex:
                st.warning(f"⚠️ No se pudo aplicar la regla {r['id_regla']}: {ex}")
                conteo = None

            resultados.append({
                "id_regla": r["id_regla"],
                "mensaje_error": r["mensaje_error"],
                "conteo": conteo,
                "severidad": r["severidad"],
                "norma": r["norma"]
            })

        df_result = pd.DataFrame(resultados)
        st.subheader("📊 Resultados de validación")
        st.dataframe(df_result, use_container_width=True)

        # Mostrar resumen por severidad
        st.markdown("### 🔎 Resumen por severidad")
        resumen = df_result.groupby("severidad")["conteo"].sum().reset_index()
        st.bar_chart(resumen, x="severidad", y="conteo")

        # Exportar
        export_excel(df_result, "resultados_motor_validaciones")
        st.success("✅ Validaciones ejecutadas correctamente.")
