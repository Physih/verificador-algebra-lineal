from pathlib import Path
import numpy as np

CARPETA  = Path(__file__).parent / "datos"

def cargar_carpeta(carpeta):
    matrices = {}
    for ruta in sorted (carpeta.glob("*.csv")):
        try:
            matrices[ruta.stem] = np.loadtxt(ruta, delimiter=",",ndmin=2)
        except ValueError as e:
            print(f"Aviso: no se pudo cargar {ruta.name}: {e}")
    return matrices

matrices_det = cargar_carpeta(CARPETA / "determinantes")
matrices_sis = cargar_carpeta(CARPETA / "sistemas")

