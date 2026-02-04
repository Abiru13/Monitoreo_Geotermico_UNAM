import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 1. Configuración de la página
st.set_page_config(page_title="SMGI - UNAM 2026", layout="wide")

# 2. Estilo UNAM (Azul y Oro)
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stButton>button { background-color: #003b5c; color: #f2c75c; border-radius: 10px; }
    h1 { color: #003b5c; border-bottom: 2px solid #f2c75c; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌋 Sistema de Monitoreo Geotérmico Inteligente")
st.subheader("Doctorado en Ingeniería - UNAM 2026")

# 3. SIDEBAR (Panel Lateral)
st.sidebar.header("Configuración")
pozo_seleccionado = st.sidebar.selectbox("Seleccione el Pozo:", ["Pozo Norte", "Pozo Sur", "Pozo Central"])
umbral_alerta = st.sidebar.slider("Umbral de Alerta (°C)", 240, 260, 253)

# 4. DATOS DE PRUEBA (Simulación)
data = {
    'Hora': ['10:00', '11:00', '12:00', '13:00', '14:00 (Pred)'],
    'Temperatura': [248.5, 249.2, 250.1, 251.8, 253.2]
}
df = pd.DataFrame(data)

# 5. MÉTRICAS PRINCIPALES
col1, col2, col3 = st.columns(3)
temp_actual = df['Temperatura'].iloc[-2]
prediccion = df['Temperatura'].iloc[-1]

with col1:
    st.metric("Temp. Actual", f"{temp_actual} °C")
with col2:
    st.metric("Predicción IA (1h)", f"{prediccion} °C", delta=f"{round(prediccion-temp_actual,2)} °C")
with col3:
    estado = "CRÍTICO" if prediccion >= 258 else "PRECAUCIÓN" if prediccion >= 253 else "NORMAL"
    st.metric("Estado de Riesgo", estado)

# 6. ALERTAS
if prediccion >= umbral_alerta:
    st.error(f"⚠️ ALERTA: Riesgo de {prediccion}°C detectado.")

# 7. GRÁFICA
st.write("### Tendencia Térmica")
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(df['Hora'], df['Temperatura'], color='#003b5c')
ax.axhline(y=umbral_alerta, color='orange', linestyle='--', label='Umbral')
ax.set_ylim(240, 260)
st.pyplot(fig)

# 8. BOTÓN
if st.button("Generar reporte técnico"):
    st.success("Reporte listo.")