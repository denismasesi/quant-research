[Quantitative Research](../README.md) / Paper replications

# Paper replications

I take one result at a time. The unit of comparison might be a single coefficient, a figure or a column of a published table. Each project records the source version, the comparison rule and any departures from the paper.

## Projects

| Paper | Target | Verdict |
| --- | --- | --- |
| [Lo (2002) · The Statistics of Sharpe Ratios](2002-lo-sharpe-ratios/README.md) | Table 2, annual multiplier from monthly returns | 19 of 19 rounded values match |

<!-- end:index -->

## Reading queue

These are candidates for future work. Each starts with a small question that can be answered before committing to a full empirical replication.

| Paper | Where I’d begin |
| --- | --- |
| [Roll (1984) · A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market](https://doi.org/10.1111/j.1540-6261.1984.tb03897.x) | Enumerate the possible bid and ask trades at three successive times. Can the covariance of price changes recover the assumed spread? |
| [Gatev, Goetzmann & Rouwenhorst (1999) · Pairs Trading](https://www.nber.org/papers/w7032) | Reconstruct one pair-selection window using only prices available at formation. Document any differences in the stock universe. |
| [Andersen et al. (2001) · Modeling and Forecasting Realized Volatility](https://www.nber.org/papers/w8160) | Rebuild one day of realized variance from intraday exchange rates. Check timestamps and overnight treatment before comparing forecasts. |

The NBER links identify the working-paper versions. A replacement dataset or a new sample period should be labeled explicitly.

[Start a replication](../GUIDE.md#replicate-a-paper) · [Replication template](../templates/replication.md)
