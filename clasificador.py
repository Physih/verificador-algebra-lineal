import numpy as np

def clasificar_sistema(A,b):
    rango_A = np.linalg.matrix_rank(A)
    Ab = np.column_stack((A,b))
    rango_Ab = np.linalg.matrix_rank(Ab)
    n = A.shape[1]

    if rango_A < rango_Ab:
        return ("Sin solucion")

    elif rango_A == rango_Ab == n:
        return ("Solucion unica")

    else :
        return f"Infinitas soluciones ({n - rango_A} variables libres)"

