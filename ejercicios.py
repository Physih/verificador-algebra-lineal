from pathlib import Path
import numpy as np


CARPETA  = Path(__file__).parent / "datos"

matrices_det = {ruta.stem: np.loadtxt(ruta, delimiter=",", ndmin=2) for ruta in sorted((CARPETA / "determinantes").glob("*.csv"))}
matrices_sis = {ruta.stem: np.loadtxt(ruta, delimiter=",", ndmin=2) for ruta in sorted ((CARPETA / "sistemas").glob("*.csv"))}


