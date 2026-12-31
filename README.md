# Verificador de álgebra lineal

Proyecto en Python y NumPy que implementa desde cero tres herramientas de álgebra lineal y compara cada resultado con NumPy.

## Qué hace

- **Determinantes** por expansión de cofactores (recursiva), comparados con `np.linalg.det`.
- **Sistemas de ecuaciones** por eliminación gaussiana con pivoteo parcial y sustitución hacia atrás. La solución se compara con `np.linalg.solve` y se verifica sustituyéndola en las ecuaciones (`A @ x = b`).
- **Clasificación de sistemas** m×n en solución única, infinitas soluciones o sin solución, con el teorema de Rouché-Frobenius.

## Objetivos

Quise aplicar lo que aprendí en mis cursos básicos de Python a los temas de Álgebra Superior: implementar desde cero el cálculo de determinantes y la resolución de sistemas de ecuaciones, y usar NumPy para comprobar que mis resultados son correctos.


## Estructura

| Archivo            | Contenido |
|--------------------|---|
| `determinantes.py` | `det_cofactores(A)` |
| `sistemas.py`      | `eliminacion_gaussiana(A, b)` |
| `clasificador.py`  | `clasificar_sistema(A, b)` |
| `ejercicios.py`    | `carga los ejercicios de datos`|
| `main.py`          | `ejecuta todo e imprime el informe` |
| `datos/determinantes/` | Una matriz por archivo CSV (`d01.csv`, `d02.csv`, …) |
| `datos/sistemas/`      | Una matriz aumentada por archivo CSV (`s01.csv`, …); la última columna es b |
| `tiempos.py` | Mide el tiempo de `det_cofactores` contra `np.linalg.det` |

## Cómo ejecutarlo

Requiere Python 3 y NumPy.

```
pip install -r requirements.txt
python main.py
```
Al ejecutar el informe con los resultados se muestra en la consola y se guarda en informe.txt, que se crea o reemplaza cada vez que corres el programa.

## Como agregar un ejercicio

Cada ejercicio es un CSV en su carpeta, con una fila de la matriz por linea y los números separados por comas.


## Ejemplo de salida

```
Determinantes
Ejercicio      det1       det2    coincide
------------------------------------------
d01           -15.0   -15.0000          Sí
d02             3.0     3.0000          Sí
d03            47.0    47.0000          Sí
d04        no es cuadrada
d05          -662.0  -662.0000          Sí
d06             0.0    -0.0000          Sí
d07            90.0    90.0000          Sí

SISTEMAS
Ejercicio   coinciden   A @ x = b solución
--------------------------------------------------
s01                SI          SI [ 2. -3.  1.]
s02        A debe ser cuadrada
s03        El sistema no tiene solución única
s04                SI          SI [1. 2. 1.]
s05        El sistema no tiene solución única

Ejercicio  tipo
--------------------------------------------------
s01        Solucion unica
s02        Infinitas soluciones (2 variables libres)
s03        Sin solucion
s04        Solucion unica
s05        Infinitas soluciones (1 variables libres)

```

## Tiempos

`tiempos.py` compara cuánto tarda `det_cofactores` con lo que tarda `np.linalg.det`, usando matrices aleatorias de n×n para n de 2 a 8. Cada tiempo es el mínimo de cuatro ejecuciones.

| n | Cofactores (ms) | NumPy (ms) | Crecimiento de cofactores |
|--:|----------------:|-----------:|--------------------------:|
| 2 |           0.047 |     0.0984 |                         — |
| 3 |           0.056 |     0.0175 |                      ×1.2 |
| 4 |           0.184 |     0.0119 |                      ×3.3 |
| 5 |           0.987 |     0.0208 |                      ×5.4 |
| 6 |           8.132 |     0.0362 |                      ×8.2 |
| 7 |          46.654 |     0.0375 |                      ×5.7 |
| 8 |         342.959 |     0.0354 |                      ×7.4 |

- **Cofactores crece como n!.** Para desarrollar una matriz de n×n hay que calcular n determinantes de tamaño n−1, así que cada fila tarda unas n veces más que la anterior. De n = 5 a n = 8, el tiempo se multiplicó por unos 350, muy cerca de 6 · 7 · 8 = 336.
- **NumPy casi no cambia.** Lleva la matriz a forma triangular, como la eliminación gaussiana de `sistemas.py`, y multiplica la diagonal. Ese método crece aproximadamente como n³. Con n = 8 ya es casi 10 000 veces más rápido.
- **Con n = 2 gana cofactores,** porque son solo dos multiplicaciones y a NumPy le cuesta más prepararse que calcular.
- **Estimación para 20×20:** t(20) ≈ t(8) · 20!/8! ≈ 650 000 años.

Los tiempos cambian según la computadora; lo que se mantiene es cómo crecen.

## Qué aprendí

En este proyecto practiqué funciones, variables y bucles, pero sobre todo entendí mucho mejor qué se puede hacer con NumPy:

- **`ndim` y `shape`.** Los usé para validar que una matriz sea cuadrada antes de calcular su determinante o resolver un sistema: `ndim` indica cuántas dimensiones tiene el array, y `shape`, su tamaño en cada una.
- **Slicing y recursión.** Para obtener cada menor, corté la matriz con slicing (sin la primera fila ni la columna j) y uní los pedazos con `np.hstack`. Luego, `det_cofactores` se llama a sí misma con ese menor y suma `signo * A[0, j] * det_cofactores(menor)` para cada columna, hasta llegar al caso base de una matriz 1×1.
- **Pivoteo parcial.** En la eliminación gaussiana, `np.argmax` junto con `np.abs` elige como pivote el de mayor valor absoluto. Así los factores quedan entre −1 y 1 y se reducen los errores de redondeo. Además, `np.isclose(M[p, k], 0)` detecta cuando incluso el mejor pivote disponible es casi 0: en ese caso el sistema no tiene solución única, y ese chequeo garantiza que nunca se divida entre 0 al calcular el factor.
- **Broadcasting.** En la operación de fila `M[i] - factor * M[k]`, un solo número multiplica la fila completa, y NumPy lo aplica a cada elemento sin necesidad de un bucle `for`. El código queda más limpio y más rápido. Funciona entre arrays de formas distintas siempre que sean compatibles; el caso más simple es un escalar con un vector o una matriz.
- **Comparar decimales con `np.isclose` y `np.allclose`, no con `==`.** Los decimales se guardan redondeados en binario y cada operación acumula pequeños errores: NumPy calculó 11.999… para un determinante que vale exactamente 12. `==` exige igualdad exacta; `isclose` acepta una tolerancia.
- **`axis`.** Indica a lo largo de qué dimensión actúa una operación. En una matriz, `axis=0` corresponde a las filas y `axis=1` a las columnas, en el mismo orden que en matemáticas: una matriz de 3×2 tiene `shape` (3, 2). Por ejemplo, `np.delete(A[1:], j, axis=1)` quita la columna j y es otra forma de armar el menor.
  Aprendí a distinguir dos tipos de operaciones: las que recorren un eje, como `M.sum(axis=0)`, que suma bajando por las filas y deja un resultado por columna, y las que eligen una posición, como `np.delete(M, 2, axis=0)`, donde el axis indica que el 2 es un número de fila.
- **`pathlib`**: aprendí a manejar rutas como objetos Path. Con Path(__file__).parent, el programa ubica la carpeta datos/ a partir de dónde está ejercicios.py, así que funciona aunque lo ejecute desde otra carpeta. Con glob("*.csv") encuentra por su cuenta los CSV de cada carpeta, y con sorted los ordena. Gracias a eso, para agregar un ejercicio basta con crear un archivo, sin cambiar el código.
- **`Diccionarios`**`primero cargué los CSV con {ruta.stem: np.loadtxt(ruta, ...) for ruta in ...}, que arma en una sola línea un diccionario con el nombre de cada archivo como clave y su matriz como valor. Después la cambié por un for con try/except, porque un try no cabe dentro de una comprensión. Las comprensiones sirven para transformaciones simples, y cuando hay que manejar errores conviene volver al for. Con .items() recorro el nombre y la matriz al mismo tiempo.
- **`Escritura de archivos`** with open(ruta, "w", encoding="utf-8") as f: abre el archivo y lo cierra automáticamente cuando termina el bloque. "w" lo crea o lo reemplaza en cada ejecución, y encoding="utf-8" evita problemas con los acentos en Windows. Con print(texto, file=f), el mismo print escribe en el archivo en vez de en la pantalla.
- **'Tiempos'** Medir tiempos: con time.perf_counter() comprobé en la práctica que el desarrollo por cofactores crece como n!, mientras que NumPy crece mucho más despacio.

## Limitaciones y próximos pasos

- El número de operaciones de los cofactores crece como n!, así que no sirve para matrices grandes. NumPy calcula el determinante con factorización LU, que es mucho más rápida.
- La eliminación solo resuelve sistemas cuadrados con solución única; los demás casos los identifica el clasificador.
- Próximos pasos: por ejemplo, vectorizar la eliminación con broadcasting o agregar Gauss-Jordan y la matriz inversa.

## Autor

Manuel Rivera, estudiante de la Licenciatura en Matemáticas, UASD.