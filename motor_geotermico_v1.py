import pandas as pd
import numpy as np
import glob
from sklearn.linear_model import LinearRegression

# 1. PARAMETROS GLOBALES
LIMITE_CRITICO = 258.0
archivos_pozos = glob.glob("Pozo_*.csv")
reporte_alertas = []

print("--- INICIANDO MOTOR DE INTEGRACION SEMANA 4 ---")

for archivo in archivos_pozos:
    try:
        # 2. CARGA Y LIMPIEZA AUTOMATICA
        df = pd.read_csv(archivo)
        df['temp_limpia'] = df['temp'].mask((df['temp'] < 0) | (df['temp'] > 500)).interpolate()
        
        X = np.array(df.index).reshape(-1, 1)
        y = df['temp_limpia'].values
        
        # 3. IA: ENTRENAMIENTO Y PREDICCION (Proxima hora)
        modelo = LinearRegression()
        modelo.fit(X, y)
        
        proxima_hora = np.array([[len(df)]])
        prediccion_1h = modelo.predict(proxima_hora)[0]
        
        # 4. CLASIFICACION DE RIESGO
        estado = "SEGURO"
        if prediccion_1h > LIMITE_CRITICO:
            estado = "CRITICO"
            print(f"[!] ALERTA detectada en {archivo}: Prediccion {prediccion_1h:.2f} C")
        
        # Guardamos los resultados en una lista
        reporte_alertas.append({
            'Pozo': archivo.replace('.csv', ''),
            'Ultima_Temp': y[-1],
            'Prediccion_1h': prediccion_1h,
            'Estado': estado
        })

    except Exception as e:
        print(f"Error procesando {archivo}: {e}")

# 5. EXPORTACION DEL REPORTE FINAL
if reporte_alertas:
    df_final = pd.DataFrame(reporte_alertas)
    df_final.to_csv('Estado_Planta_Predictivo.csv', index=False)
    print("\n--- PROCESO FINALIZADO ---")
    print(df_final)
    print("\nSe ha generado 'Estado_Planta_Predictivo.csv'.")
else:
    print("\n[!] No se encontraron archivos Pozo_*.csv para procesar.")