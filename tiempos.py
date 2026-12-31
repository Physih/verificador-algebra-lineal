import time
import numpy as np
from determinantes import det_cofactores

rng = np.random.default_rng(0)

print(f"{'n':>3} {'cofactores(ms)':>16} {'NumPy (ms)':>12}")
print("=" *33)


for n in range(2, 9):
    A = rng.random((n, n))

    inicio = time.perf_counter()
    det_cofactores(A)
    t_cof = time.perf_counter() - inicio

    inicio = time.perf_counter()
    np.linalg.det(A)
    t_np = time.perf_counter() - inicio

    print(F"{n:>3} {t_cof * 1000:>16.3f} {t_np *1000:>12.3}")
