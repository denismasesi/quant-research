[Quantitative Research](../../README.md) / [Original research](../README.md)

# How long does a shock last?

**Analytical extension** · [Lo (2002), Table 2 replication](../../replications/2002-lo-sharpe-ratios/README.md) · [Code](run.py) · [Results](results/horizons.csv)

Suppose two strategies have identical monthly means, identical monthly volatility and the same 0.40 correlation between consecutive months. One has a **12-month Sharpe multiplier of 2.63**. The other has a **multiplier of 2.36**. Where does the gap come from?

![The two correlated models have equal Sharpe multipliers at one and two months. At twelve months MA(1) is at 2.63 and AR(1) is at 2.36.](results/horizons.svg)

## The experiment

Take two stationary models for monthly excess returns. Each has the same positive mean and unit variance. Use independent, mean-zero, unit-variance shocks over time. Write $X_t$ for the return after subtracting its mean.

| Model | Centered monthly return | Lag 1 | Lag 2 | Lag 3 |
| --- | --- | ---: | ---: | ---: |
| Moving average, MA(1) | $X_t=(e_t+0.5e_{t-1})/\sqrt{1.25}$ | 0.40 | 0 | 0 |
| Autoregressive, AR(1) | $X_t=0.4X_{t-1}+\sqrt{0.84}e_t$ | 0.40 | 0.16 | 0.064 |

The MA coefficient of **0.5** gives a correlation of **0.4** because consecutive observations share one shock and $0.5/(1+0.5^2)=0.4$. The AR model carries part of each shock forward indefinitely. An uncorrelated series supplies a reference.

**Prediction** · With positive correlations beyond the first month, AR(1) should have a smaller multiplier for every horizon above two months. If the models differ at two months, the comparison has failed to hold the first correlation fixed.

## Why month three matters

For January and February, both models give the sum a variance of $2 + 2(0.4) = 2.8$. Add March and the models agree on the January–February and February–March pairs. They disagree on January–March.

- **MA(1)** gives the three-month sum a variance of $3 + 2(0.4 + 0.4) = 4.60$.
- **AR(1)** adds $2(0.16)$ for January–March, bringing the variance to $4.92$.

The numerator of the Sharpe ratio is the same. The larger denominator produces a smaller multiplier.

| Months | Uncorrelated | MA(1) | AR(1) | MA minus AR |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1.0000 | 1.0000 | 1.0000 | 0.0000 |
| 2 | 1.4142 | 1.1952 | 1.1952 | 0.0000 |
| 3 | 1.7321 | 1.3988 | 1.3525 | 0.0463 |
| 6 | 2.4495 | 1.8974 | 1.7476 | 0.1497 |
| 12 | 3.4641 | 2.6312 | 2.3635 | 0.2677 |

Differences use unrounded values. For a monthly Sharpe of 0.50, the 12-month values would be **1.32** and **1.18** for MA and AR respectively.

## Reproduce and challenge the result

```bash
python studies/return-persistence/run.py
```

Run from the repository root with Python 3.10+. The script builds a correlation matrix for each horizon, sums its elements, then divides the horizon by the square root of that sum. This implements the stationary aggregation identity in [Lo (2002), equation 20](https://traders.studentorg.berkeley.edu/papers/The-Statistics-of-Sharpe-Ratios.pdf#page=5) with two different correlation sequences. No data download or random sampling is involved.

The [tests](../../tests/test_research.py) check the two-month tie, the first divergence and the 12-month values. As a control, try setting both coefficients to zero in a scratch copy. All three columns should coincide.

**Limit** · This comparison concerns population moments of summed returns. It says nothing about which model fits a particular market, whether either coefficient can be estimated reliably, or how compounded wealth behaves.

**Open question** · How much data would it take to distinguish the two models from sample autocorrelations alone?
