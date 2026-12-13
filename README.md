# Quantitative Research

[**Denis Masesi**](https://github.com/denismasesi)  ·  [Paper replications](replications/README.md)  ·  [Original research](studies/README.md)  ·  [Research guide](GUIDE.md)

I’m Denis, a quantitative researcher interested in **statistical arbitrage, volatility modeling and market microstructure**. When I read a paper, I like to pick one number I should be able to reproduce. Once I understand where it comes from, I change one assumption and see what moves.

This is where I keep those replications and the research questions they lead to.

## What can a monthly Sharpe tell us about a year?

Imagine two strategies with the same monthly Sharpe ratio. Even the correlation between consecutive months is identical. Would you expect the same annual Sharpe?

![Sharpe multipliers over 12 months. Two models with identical one-month autocorrelation agree through month two, then diverge to 2.63 and 2.36. The uncorrelated benchmark reaches 3.46.](studies/return-persistence/results/horizons.svg)

**The two correlated models part ways in month three.** Both agree on how January relates to February and how February relates to March. Only one carries January’s shock into March. That extra covariance raises the risk of the three-month sum and lowers its Sharpe ratio.

[Read the two-model comparison →](studies/return-persistence/README.md) · [Inspect the numbers](studies/return-persistence/results/horizons.csv)

## Research index

| Project | What I checked | Result |
| --- | --- | --- |
| [**Lo (2002) · The Statistics of Sharpe Ratios**](replications/2002-lo-sharpe-ratios/README.md) | Can I recover the 12-month column of Table 2 from the covariance formula? | All 19 entries match to two decimals. |
| [**How long does a shock last?**](studies/return-persistence/README.md) | If two models agree on adjacent months, how much do later months matter? | At a lag-one correlation of 0.40, the annual multipliers are 2.63 for MA(1) and 2.36 for AR(1). |

Both examples use theoretical models. They require no market data and make no claims about realized performance.

## Questions on my desk

| Area | Next question | First comparison |
| --- | --- | --- |
| Statistical arbitrage | How quickly does a short-lived signal decay? | Keep the signals fixed and delay execution by one bar. |
| Volatility | When does a faster forecast earn its extra complexity? | Compare a rolling variance with an exponentially weighted estimate on the same unseen dates. |
| Market microstructure | How much of a short-term reversal comes from the bid–ask spread? | Measure reversals using trades and synchronized quote midpoints. |

## How I work

1. **Name the target.** For a paper, record the table, row, sample and units. For an original idea, write down what would change my mind.
2. **Rebuild the baseline.** Keep the inputs, code and result together. Show the gap between published and computed values, even when it’s inconvenient.
3. **Change one thing.** Give each extension its own question. Separate what the data show from what the model assumes.

## Run the featured work

From the repository root, use Python 3.10 or newer. Both examples run offline with the standard library.

```bash
python tools/reproduce.py
python -m unittest discover -s tests -v
```

The first command rebuilds both tables and figures. The second checks the calculations and the project setup tool.

[Start a replication](GUIDE.md#replicate-a-paper) · [Design a study](GUIDE.md#start-an-original-study) · [Browse the templates](templates/README.md)

---

I welcome corrections, especially if you can trace a discrepancy to a specific assumption or line of code. [Find me on GitHub](https://github.com/denismasesi) or [reach me on X](https://x.com/denismasesi).
