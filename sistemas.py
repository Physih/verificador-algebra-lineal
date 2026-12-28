import numpy as np


def eliminacion_gaussiana(A, b, tol= 1e-8):
#resolver ax = b por eliminacion gaussiana con pivoteo parcial

    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("A debe ser cuadrada")

    n = A.shape[0]
    if len(b) != n:
        raise ValueError("b debe tener tantas entradas como filas A")

    M = np.column_stack((A, b)).astype(float)

    for k in range(n):
        p = np.argmax(np.abs(M[k:, k])) + k

        if np.isclose(M[p, k], 0, atol=tol):
            raise ValueError("El sistema no tiene solución única")

        M[[k, p]] = M[[p, k]]

        for i in range(k + 1, n):
            factor =  M[i, k] / M[k, k]
            M[i] = M[i] - factor * M[k]

    x = np.zeros(n)
    for i in range(n -1, -1, -1):
        suma = M[i, i+1:n] @ x[i+1:]
        x[i] = (M[i,n]-suma)/M[i,i]
    return x