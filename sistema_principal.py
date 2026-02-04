import subprocess
import sys
import os

def ejecutar_sistema():
    # Forzamos al script a trabajar en tu carpeta del Escritorio
    ruta_trabajo = r"C:\Users\jrafa\OneDrive\Documentos\Escritorio\Proyecto_Geotermia_Python"
    os.chdir(ruta_trabajo)

    print("==================================================")
    print("   SISTEMA DE MONITOREO GEOTERMICO INTELIGENTE   ")
    print("             UNAM - DOCTORADO 2026               ")
    print(f" DIRECTORIO ACTIVO: {os.getcwd()}")
    print("==================================================\n")

    python_real = sys.executable
    scripts = [
        ("Motor de IA", "motor_geotermico_v1.py"),
        ("Dashboard Visual", "dashboard_riesgo.py"),
        ("Generador de Minutas", "generador_minutas.py")
    ]

    for i, (nombre, archivo) in enumerate(scripts, 1):
        if os.path.exists(archivo):
            print(f"[{i}/3] Ejecutando {nombre}...")
            # Ejecución limpia
            subprocess.run([python_real, archivo])
            print(f"  --> Finalizado.")
        else:
            print(f"  --> ERROR: No se encontro '{archivo}' en la carpeta.")

    print("\n==================================================")
    print("      PROCESO DE MONITOREO COMPLETADO CON EXITO   ")
    print("==================================================")

if __name__ == "__main__":
    ejecutar_sistema()