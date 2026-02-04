# 🌋 Sistema de Monitoreo Geotérmico Inteligente (SMGI)
### Proyecto de Vigilancia Predictiva - Doctorado UNAM 2026

Este sistema es una herramienta de **mantenimiento predictivo** diseñada para automatizar la recolección, análisis y visualización de datos térmicos en pozos geotérmicos. Utiliza técnicas de **Machine Learning** para anticipar condiciones críticas de operación.

---

## 📋 Arquitectura del Sistema

El sistema opera bajo un modelo de pipeline secuencial orquestado por un script maestro:

1.  **Ingesta y Limpieza (`motor_geotermico_v1.py`)**:
    * Carga datos históricos de sensores.
    * Aplica interpolación para corregir valores nulos.
    * Entrena un modelo de **Regresión Lineal** para predecir la temperatura a corto plazo (T+1h).
2.  **Visualización Ejecutiva (`dashboard_riesgo.py`)**:
    * Genera un gráfico de barras comparativo de todos los pozos.
    * Implementa un semáforo visual: **Verde** (Seguro) y **Rojo** (Crítico > 258°C).
3.  **Reporteo Automático (`generador_minutas.py`)**:
    * Analiza las predicciones y detecta márgenes de seguridad.
    * Emite alertas de **PRECAUCIÓN** si la temperatura se acerca a los 253°C.
4.  **Orquestador (`sistema_principal.py`)**:
    * Coordina la ejecución de los tres módulos anteriores en un solo flujo de trabajo.



---

## 🛠️ Requisitos Técnicos

Para ejecutar este proyecto, se requiere **Python 3.10+** y las siguientes bibliotecas científicas:

```powershell
python -m pip install pandas numpy scikit-learn matplotlib