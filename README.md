# Cantor Set

Calcula el Conjunto de Cantor en Rust y lo explora en Python, con zoom y las coordenadas de cada intervalo.

*Computes the Cantor set in Rust and explores it in Python, with zoom, interval coordinates, and a measured comparison against pure Python.*

![Las primeras iteraciones del Conjunto de Cantor](imagenes/cantor.png)

Se parte del intervalo [0, 1] y en cada paso se quita el tercio central de cada pieza. Tras *n* pasos quedan 2ⁿ intervalos que miden en total (2/3)ⁿ: cada vez son más, pero su longitud tiende a cero.

## Para qué sirve Rust aquí

Los intervalos se duplican en cada paso: en la iteración 22 ya son más de cuatro millones. Ese cálculo vive en una función de Rust ([`lib.rs`](CantorLib/src/lib.rs)) que Python importa como cualquier módulo, gracias a [PyO3](https://pyo3.rs). Python se encarga de dibujar.

## Cuánto gana

El mismo algoritmo en los dos lenguajes, mediana de varias repeticiones:

| Iteraciones | Intervalos | Python puro | Rust desde Python | Mejora |
|---:|---:|---:|---:|---:|
| 10 | 1 024 | 0.12 ms | 0.04 ms | 3.1× |
| 14 | 16 384 | 2.7 ms | 1.2 ms | 2.3× |
| 18 | 262 144 | 61 ms | 35 ms | 1.7× |
| 22 | 4 194 304 | 1037 ms | 653 ms | 1.6× |

La mejora es modesta, y la razón es lo interesante: en la iteración 22, Rust solo tarda unos 100 ms en calcular. El resto se va en convertir cada intervalo en un objeto de Python. Por eso NumPy, que trabaja sobre un solo bloque de memoria, tarda 72 ms en el mismo caso. El siguiente paso es que Rust devuelva ese bloque directamente.

Medido con `medir.py` en un Ryzen 5 5600H, Python 3.13 y Rust 1.94.

## Cómo correrlo

En Linux, con Python 3.8 o más nuevo y [Rust](https://rustup.rs) 1.85 o más nuevo:

```bash
git clone https://github.com/Jowl0/Conjunto_De_Cantor.git
cd Conjunto_De_Cantor
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

python cantor.py   # compila la parte de Rust, pide las iteraciones y abre la ventana
python medir.py    # repite la tabla de tiempos
```

Para empezar, prueba con 10 iteraciones. La ventana permite acercarse a cualquier zona.

## Archivos

| Archivo | Qué hace |
|---|---|
| [`CantorLib/src/lib.rs`](CantorLib/src/lib.rs) | Cálculo de los intervalos (Rust) |
| [`cantor.py`](cantor.py) | Ventana interactiva (matplotlib) |
| [`medir.py`](medir.py) | Comparación de tiempos |
| [`Conjunto_de_Cantor.pdf`](Conjunto_de_Cantor.pdf) | La teoría y el desarrollo, en LaTeX |

Trabajo de Análisis Matemático, ESFM (IPN), 2026. Joel Reyes García.

Licencia [MIT](LICENSE).
