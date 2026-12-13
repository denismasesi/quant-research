[Quantitative Research](README.md) / Research guide

# From a question to a reproducible result

A paper replication asks whether a specific published number can be recovered. An original study asks a question you define. When a replication raises a new question, keep the original comparison intact and link the projects in both directions.

Run the commands below from the repository root with Python 3.10 or newer. On Windows, `py` can stand in for `python` if that’s how your interpreter is installed.

## Replicate a paper

Choose the source version, result and acceptable discrepancy before running the analysis. For example, to open a project on [Roll’s spread estimator](https://doi.org/10.1111/j.1540-6261.1984.tb03897.x), run

```bash
python tools/new.py replication 1984-roll-spread "Roll (1984) · Inferring the bid-ask spread"
```

1. Open `replications/1984-roll-spread/README.md`. The [replication template](templates/replication.md) asks for the published target, model, assumptions and comparison rule.
2. Start small. Here, the first target could be the relation between the spread and the covariance of successive price changes. Check the algebra before bringing in market data.
3. Record the difference at full precision. Explain rounding separately. If you use substitute data, identify what is still comparable.
4. Update the new row in [Paper replications](replications/README.md). Give the exact scope, such as “three cells matched, one unresolved.”

For a working example, compare [Lo’s input values](replications/2002-lo-sharpe-ratios/targets.csv) with the [generated table](replications/2002-lo-sharpe-ratios/results/comparison.csv).

## Start an original study

Choose a short, descriptive name. The optional `--data` flag adds a record for empirical inputs to either type of project.

```bash
python tools/new.py study execution-delay "How much does one bar of delay cost?" --data
```

1. Open `studies/execution-delay/README.md`. State a prediction, what stays fixed and the comparison that would change your mind.
2. Complete `DATA.md`. For this example, define a bar’s duration, the timestamp at which the signal becomes knowable, the first available fill and the units of trading costs.
3. Pair each baseline observation with its delayed counterpart. Decide in advance how to handle a missing fill and whether the exit moves too. Record all runs, including results that weaken the hypothesis.
4. Replace “Design” and “Pending” in [Original research](studies/README.md) with the test and a one-sentence conclusion. If the study grew from a replication, link back to it.

The generator creates the Markdown files and updates only the corresponding collection index. It refuses duplicate project names. You can also copy the [study template](templates/study.md) by hand and add the index row yourself.

## Project layout

Keep the files that explain a result beside the code that produces it. Start with a README and add the rest as the project needs them.

```text
replications/1984-roll-spread/      # Or studies/execution-delay/
├── README.md                      # Question, decisions, results and rerun steps
├── DATA.md                        # Source, vintage, access and transformations
├── data/                          # Local inputs, ignored by Git
├── notebooks/                     # Optional exploration
├── run.py                         # Script that regenerates the reported output
├── requirements.txt               # Only for external dependencies
└── results/
    ├── comparison.csv             # Small, shareable result table
    └── figure.svg                 # Figure built from the same table
```

- A notebook is useful for exploration. Put the steps needed for the published result in a script or a notebook that runs from a fresh kernel.
- Keep dependencies per project when environments differ. Record the Python version, exact package versions and seeds in the project.
- Put data in the ignored `data/` directory. Keep credentials, proprietary inputs and restricted work outside the public repository. Review staged files and notebook outputs before sharing. A Git ignore rule cannot remove files already tracked.
- The [data template](templates/data.md) records enough information for someone with the same access to rebuild the sample. Publish only outputs you are allowed to share.

## Finish a project

- [ ] Every reported number has a unit, a source and a reproducible calculation.
- [ ] The method survives a simple check with a known answer.
- [ ] Empirical results include sample counts, relevant uncertainty and an account of missing data.
- [ ] All links work, file paths are relative and a clean run recreates the main result.
- [ ] The collection index shows the outcome, including unresolved discrepancies or null results.
- [ ] The main README features only the projects you want a new reader to open first.

`python tools/reproduce.py` rebuilds the two bundled examples. Future projects have their own run commands so a reader can still reproduce the featured work without downloading unrelated datasets.
