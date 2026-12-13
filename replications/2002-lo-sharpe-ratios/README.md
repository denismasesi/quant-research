[Quantitative Research](../../README.md) / [Paper replications](../README.md)

# When does the square-root rule hold?

**Andrew W. Lo (2002)** · [*The Statistics of Sharpe Ratios*](https://doi.org/10.2469/faj.v58.n4.2453) · *Financial Analysts Journal*, 58(4), 36–52.

**Target** · [Table 2, page 41, column q = 12](https://traders.studentorg.berkeley.edu/papers/The-Statistics-of-Sharpe-Ratios.pdf#page=6)  
**Verdict** · All 19 multipliers agree at the two decimals printed in the paper.

A monthly Sharpe ratio of 0.50 becomes about 1.73 over a year under the familiar square-root rule. Set the correlation between adjacent months to +0.20 in a first-order autoregressive model and the annual value falls to about 1.44. The monthly Sharpe hasn’t changed. The amount of risk that accumulates over a year has.

![Annual Sharpe multiplier under AR(1), decreasing from 12.06 at correlation −0.9 through 3.46 at zero to 1.21 at +0.9.](results/annualization.svg)

## How to read the calculation

Take a stationary series of monthly excess returns with finite, positive variance. Add the returns over `q` months, ignoring compounding as in [Lo’s equations 16–20](https://traders.studentorg.berkeley.edu/papers/The-Statistics-of-Sharpe-Ratios.pdf#page=5). A Sharpe ratio here is a population mean excess return divided by its standard deviation.

The expected sum grows by a factor of `q`. Its variance also includes the covariance of every pair of months. There are `q − k` pairs separated by `k` months, and each pair enters the variance twice. In the AR(1) model the correlation for such a pair is the lag-one correlation raised to power `k`.

$$
\frac{\mathrm{SR}_q}{\mathrm{SR}_1}
= \frac{q}{\sqrt{q+2\sum_{k=1}^{q-1}(q-k)\rho^k}}
$$

For a nonzero monthly Sharpe the ratio above is the scaling factor. Equivalently, multiply any monthly Sharpe by the right-hand side. At zero autocorrelation all the extra terms vanish and the factor reduces to $\sqrt{q}$.

## Published and computed values

| Lag-one correlation | Published | Computed | Rounded match |
| ---: | ---: | ---: | :---: |
| −0.20 | 4.17 | 4.170848 | Yes |
| 0.00 | 3.46 | 3.464102 | Yes |
| +0.20 | 2.88 | 2.878849 | Yes |
| +0.40 | 2.36 | 2.363514 | Yes |

[All 19 comparisons, including signed differences](results/comparison.csv) · [Source values](targets.csv) · [Implementation](run.py)

**Comparison rule** · Format each computed value to two decimals and compare it with the printed cell. The largest absolute difference before rounding is about 0.00481 at +0.30. The paper’s printed precision limits the comparison.

## Reproduce

From the repository root with Python 3.10+ and no additional packages, run

```bash
python replications/2002-lo-sharpe-ratios/run.py
```

The program reads the manually transcribed correlation grid and target values in `targets.csv`, calculates each factor using only the correlation and horizon, and writes `results/comparison.csv`. Differences appear as computed minus printed. A mismatch produces a nonzero exit status. Run `python tools/reproduce.py` to refresh the charts too.

## Scope

This is a numerical check of one theoretical column. It leaves the other horizons, sampling uncertainty, fund histories and empirical rankings outside the scope of the replication. The code uses a finite covariance sum. A [separate test](../../tests/test_research.py) checks it against the closed form in equation 22.

**Next question** · [What happens if the first correlation stays the same but the later correlations disappear?](../../studies/return-persistence/README.md)
