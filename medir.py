"""Compara el cálculo en Rust (CantorLib) contra el mismo algoritmo en Python.

Uso: python medir.py            (requiere CantorLib.so; lo genera cantor.py)
Reporta la mediana de varias repeticiones, en milisegundos.
"""
import statistics
import sys
import time

import numpy as np

sys.path.insert(0, ".")
import CantorLib


def cantor_python(iteraciones):
    """El mismo algoritmo de CantorLib/src/lib.rs, en Python puro."""
    intervalos = [(0.0, 1.0)]
    for _ in range(iteraciones):
        nuevos = []
        for inicio, fin in intervalos:
            distancia = (fin - inicio) / 3.0
            nuevos.append((inicio, inicio + distancia))
            nuevos.append((fin - distancia, fin))
        intervalos = nuevos
    return intervalos


def cantor_numpy(iteraciones):
    """Versión vectorizada, como referencia."""
    x = np.array([[0.0, 1.0]])
    for _ in range(iteraciones):
        d = (x[:, 1] - x[:, 0]) / 3.0
        y = np.empty((2 * len(x), 2))
        y[0::2, 0], y[0::2, 1] = x[:, 0], x[:, 0] + d
        y[1::2, 0], y[1::2, 1] = x[:, 1] - d, x[:, 1]
        x = y
    return x


def mediana_ms(f, n, repeticiones):
    tiempos = []
    for _ in range(repeticiones):
        t = time.perf_counter()
        r = f(n)
        tiempos.append((time.perf_counter() - t) * 1000)
        del r
    return statistics.median(tiempos)


if __name__ == "__main__":
    assert CantorLib.conjunto_de_cantor(12) == cantor_python(12)
    assert np.array_equal(np.array(cantor_python(12)), cantor_numpy(12))
    print("| Iteraciones | Intervalos | Python puro | Rust | Veces más rápido | NumPy |")
    print("|---:|---:|---:|---:|---:|---:|")
    for n in (10, 14, 18, 20, 22):
        rep = 31 if n < 18 else 9
        p = mediana_ms(cantor_python, n, rep)
        r = mediana_ms(CantorLib.conjunto_de_cantor, n, rep)
        v = mediana_ms(cantor_numpy, n, rep)
        print(f"| {n} | {2**n:,} | {p:.2f} ms | {r:.2f} ms | {p / r:.1f}× | {v:.2f} ms |")
