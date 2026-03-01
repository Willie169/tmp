
# Introduction to Fourier Series

A mathematical representation of periodic functions

---

## Motivation

Many periodic functions can be represented
as combinations of sinusoidal functions.

For example:

$$
f(x) = \frac{x}{\pi},
\qquad -\pi < x < \pi
$$

---

## Fourier Series

A periodic function can be represented as

$$
f(x) =
\frac{a_0}{2}
+
\sum_{n=1}^{\infty}
\left(
a_n \cos(nx) + b_n \sin(nx)
\right)
$$

where

$$
a_n = \frac{1}{\pi}
\int_{-\pi}^{\pi} f(x)\cos(nx)\,dx
$$

$$
b_n = \frac{1}{\pi}
\int_{-\pi}^{\pi} f(x)\sin(nx)\,dx
$$

---

## Example: Square Wave

Consider the periodic square wave.

Its Fourier series is

$$
f(x) =
\frac{4}{\pi}
\sum_{k=0}^{\infty}
\frac{\sin((2k+1)x)}{2k+1}
$$

---

## Implementation

We can approximate the square wave using Python.

```python
import numpy as np

def fourier(x, N):
    result = np.zeros_like(x)

    for k in range(N):
        n = 2*k + 1
        result += np.sin(n*x) / n

    return 4/np.pi * result
```

---

## Conclusion

- Periodic functions can be decomposed into harmonics.
- Fourier coefficients describe the contribution of each harmonic.
- Finite Fourier sums approximate the original function.

---

# Thank You
