import numpy as np
from ejercicios import matrices_det, matrices_sis
from determinantes import det_cofactores
from sistemas import eliminacion_gaussiana
from clasificador import clasificar_sistema
from pathlib import Path

RUTA_INFORME = Path(__file__).parent / "informe.txt"
def escribir(texto=""):
    print(texto)
    print(texto, file=f)
with open(RUTA_INFORME, "w", encoding="utf-8") as f:

    escribir("Determinantes")
    escribir(f"{'Ejercicio':<10} {'det1':>8} {'det2':>10} {'coincide':>11}")
    escribir("-" * 42)

    for nombre, D in matrices_det.items():
        try:
            det1 = det_cofactores(D)
            det2 = np.linalg.det(D)
            coincide = "Sí" if np.isclose(det1, det2) else "No"
            escribir(f"{nombre:<10} {det1:>8} {det2:>10.4f} {coincide:>11}")
        except ValueError:
            escribir(f"{nombre:<10} no es cuadrada")

    #Seccion 2: sistemas

    sis_ab = [(nombre, E[:, :-1], E[:, -1]) for nombre, E in matrices_sis.items()]

    escribir()
    escribir("SISTEMAS")
    escribir(f"{'Ejercicio':<10} {'coinciden':>10} {'A @ x = b':>11} solución")
    escribir("-" * 50)

    for nombre, A, b in sis_ab:

        try:
            x = eliminacion_gaussiana(A, b)
            coincide = "SI" if np.allclose(x, np.linalg.solve(A,b)) else "NO"
            verifica = "SI" if np.allclose(A @ x, b) else "NO"
            escribir(f"{nombre:<10} {coincide:>10} {verifica:>11} {x}")
        except ValueError as e:
            escribir(f"{nombre:<10} {e}")

    #Seccion 3: Clasificador

    escribir()
    escribir("Clasificador")
    escribir(f"{'Ejercicio':<10} tipo")
    escribir("-" * 50)

    for nombre, A, b in sis_ab:

        escribir(f"{nombre:<10} {clasificar_sistema(A,b)}")