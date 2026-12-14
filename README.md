# Cantor Set

**English** | [Español](README.es.md)

Computes the Cantor set in Rust and explores it in Python, with zoom and the coordinates of every interval.

![The first iterations of the Cantor set](imagenes/cantor.png)

Each row is one step; the number is how many intervals it has.

Start with the interval [0, 1] and, at each step, remove the open middle third of every piece. After *n* steps there are 2ⁿ intervals with a total length of (2/3)ⁿ: there are more and more of them, yet their total length tends to zero.

## What Rust does here

The number of intervals doubles at every step, so by iteration 22 there are more than four million. That computation lives in a Rust function ([`lib.rs`](CantorLib/src/lib.rs)) that Python imports like any other module, thanks to [PyO3](https://pyo3.rs). Python does the drawing.

## How much faster it is

The same algorithm in both languages, median of several runs:

| Iterations | Intervals | Pure Python | Rust from Python | Speedup |
|---:|---:|---:|---:|---:|
| 10 | 1,024 | 0.12 ms | 0.04 ms | 3.1× |
| 14 | 16,384 | 2.7 ms | 1.2 ms | 2.3× |
| 18 | 262,144 | 61 ms | 35 ms | 1.7× |
| 22 | 4,194,304 | 1037 ms | 653 ms | 1.6× |

The speedup is modest, and the reason is the interesting part: at iteration 22, Rust spends only about 100 ms computing. The rest goes into converting every interval into a Python object. That is why NumPy, which works on a single block of memory, takes 72 ms for the same case. The next step is to have Rust return that block directly.

Measured with `medir.py` on a Ryzen 5 5600H, Python 3.13 and Rust 1.94.

## Running it

On Linux, with Python 3.8 or newer and [Rust](https://rustup.rs) 1.85 or newer:

```bash
git clone https://github.com/Jowl0/cantor-set.git
cd cantor-set
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

python cantor.py   # builds the Rust part, asks for the number of iterations and opens the window
python medir.py    # reproduces the timing table
```

Try 10 iterations to begin with. You can zoom into any region of the window. The program's prompts are in Spanish.

## Files

| File | What it does |
|---|---|
| [`CantorLib/src/lib.rs`](CantorLib/src/lib.rs) | Computes the intervals (Rust) |
| [`cantor.py`](cantor.py) | Interactive window (matplotlib) |
| [`medir.py`](medir.py) | Timing comparison |
| [`Conjunto_de_Cantor.pdf`](Conjunto_de_Cantor.pdf) | The theory and its development, written in LaTeX (in Spanish) |

Mathematical Analysis coursework, ESFM (IPN), 2026. Joel Reyes García.

[MIT](LICENSE) license.
