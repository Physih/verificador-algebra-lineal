import numpy as np

A = np.array([[1, 2, 3], [5, 6, 7], [9, 10, 11]])


def det_cofactores(A):
   if A.ndim != 2 or A.shape[0] != A.shape[1]:
       raise ValueError("A debe ser cuadrada")

   if A.shape[0] == 1:
       return A[0,0]

   n = A.shape[0]
   total = 0
   for j in range(n):
       menor = np.hstack((A[1:, :j], A[1:, j +1:]))
       signo = (-1) ** j
       total += signo * A[0, j] * det_cofactores(menor)
   return total