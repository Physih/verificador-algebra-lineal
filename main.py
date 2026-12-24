import numpy as np
from ejercicios import matrices_det, matrices_sis
from determinantes import det_cofactores
from sistemas import eliminacion_gaussiana
from clasificador import clasificar_sistema


print("Determinantes")
print(f"{'Ejercicio':<10} {'det1':>8} {'det2':>10} {'coincide':>11}")
print("-" * 42)

for i, D in enumerate(matrices_det, start=1):
    try:
        det1 = det_cofactores(D)
        det2 = np.linalg.det(D)
        coincide = "Sí" if np.isclose(det1, det2) else "No"
        print(f"{i:<10} {det1:>8} {det2:>10.4f} {coincide:>11}")
    except ValueError:
        print(f"{i:<10} no es cuadrada")

#Seccion 2: sistemas
print()
print("SISTEMAS")
print(f"{'Ejercicio':<10} {'coinciden':>10} {'A @ x = b':>11} solución")
print("-" * 50)

for i, E in enumerate(matrices_sis, start=1):
    A = E[:, :-1]
    b = E[:, -1]
    try:
        x = eliminacion_gaussiana(A, b)
        coincide = "SI" if np.allclose(x, np.linalg.solve(A,b)) else "NO"
        verifica = "SI" if np.allclose(A @ x, b) else "NO"
        print(f"{i:<10} {coincide:>10} {verifica:>11} {x}")
    except ValueError as e:
        print(f"{i:<10} {e}")

#Seccion 3: Clasificador

print()
print("Clasificador")
print(f"{'Ejercicio':<10} tipo")
print("-" * 50)

for i, E in enumerate(matrices_sis, start=1):
    A = E[:, :-1]
    b = E[:, -1]
    print(f"{i:<10} {clasificar_sistema(A,b)}")