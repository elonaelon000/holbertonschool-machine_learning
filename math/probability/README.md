# Probability distributions

Holberton School Machine Learning exercises for discrete and continuous probability distributions (tasks 0-12).

| File | Distribution | Methods | Tasks |
| --- | --- | --- | --- |
| `poisson.py` | Poisson | `__init__`, `pmf`, `cdf` | 0-2 |
| `exponential.py` | Exponential | `__init__`, `pdf`, `cdf` | 3-5 |
| `normal.py` | Normal | `__init__`, `z_score`, `x_value`, `pdf`, `cdf` | 6-9 |
| `binomial.py` | Binomial | `__init__`, `pmf`, `cdf` | 10-12 |

Each module exposes one class without external dependencies. You can import the class directly from its file. Data-based parameters use the mean and population variance; the binomial method-of-moments estimate rounds the number of trials before recalculating the success probability.

## Run examples

Run from this directory:

```bash
python3 - <<'PY'
from poisson import Poisson
from exponential import Exponential
from normal import Normal
from binomial import Binomial

print('Poisson P(X=9):', Poisson(lambtha=5).pmf(9))
print('Exponential F(1):', Exponential(lambtha=2).cdf(1))
print('Normal z(90):', Normal(mean=70, stddev=10).z_score(90))
print('Binomial F(30):', Binomial(n=50, p=0.6).cdf(30))
PY
```

The provided `0-main.py` through `12-main.py` exercise scripts can also be run when they are available locally; their random-data examples require NumPy.

**Note on Normal CDF:** The `cdf()` implementation uses the five-term Taylor series for the error function to reproduce the course's published Task 9 example output. It is an approximation and can be inaccurate for large absolute z-scores; for production numerical work, use a library implementation such as `math.erf`.

**Note on Binomial CDF:** Following the exercise specification, `cdf(k)` returns 0 when `k` is outside `0..n` (including `k > n`), even though the mathematical CDF equals 1 above `n`.
