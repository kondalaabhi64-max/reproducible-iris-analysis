# Reproducible Iris analysis

Question: how much longer are Versicolor petals than Setosa petals on average? This is a descriptive comparison, not a causal claim.

## Run
Clone this repository, install Python 3.11.9, and from the repository root run:

```sh
python run.py
```
Internet access is needed for the initial download. No third-party packages are required. The script downloads the unmodified UCI archive to `data/raw/iris.zip`, validates group sizes and the expected mean difference, and generates `results/summary.csv` and `results/difference.txt`. Expected difference: approximately 2.80 cm (validated to two decimal places; full computed value is reported to three).

## Licences
Code: MIT (LICENSE). Data: CC BY 4.0 (DATA_LICENSE.md). Dataset DOI: https://doi.org/10.24432/C56C76.

## Reproducibility
The Actions workflow runs the same command on a clean Ubuntu runner. AI assistance was used to generate the initial implementation and documentation; review and verify before submitting coursework.
