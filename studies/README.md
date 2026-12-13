[Quantitative Research](../README.md) / Original research

# Original research

This is where I develop my own questions, including extensions of papers I’ve replicated. Each study identifies the assumption being changed and the result that would challenge the idea.

## Projects

| Study | Design | Finding |
| --- | --- | --- |
| [How long does a shock last?](return-persistence/README.md) | Match adjacent-month correlations in two return models | The multipliers first differ at three months. |

<!-- end:index -->

## Ideas to test

| Question | Hold fixed | Change | Measure |
| --- | --- | --- | --- |
| Does a reversal survive a realistic delay? | Universe, signal timestamps, horizon and fees | First executable price versus one bar later | Paired change in net returns |
| When does a volatility forecast adapt too slowly? | Forecast dates, training sample and target | Equal versus exponential weighting | Difference in out-of-sample loss |
| Is the last trade a good proxy for the market price? | Instrument and observation times | Trade price versus quote midpoint | Lag-one covariance of price changes |

[Design a study](../GUIDE.md#start-an-original-study) · [Study template](../templates/study.md)
