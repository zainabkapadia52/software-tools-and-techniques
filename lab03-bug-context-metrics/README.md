# Lab 3: Multi-Metric Bug Context Analysis in Bug-Fix Commits

Lab 3 of Software Tools & Techniques: how big are bug fixes? It builds on the Optuna bug-fix commits from [Lab 2](../lab02-commit-message-rectification) and measures each change two ways.

| Script | What it does | Output |
|---|---|---|
| `baseline.py` | Dataset overview: commits vs files, file extensions, fix types | `plots/` |
| `structural.py` | Runs **radon** on each file before and after the fix: maintainability index, cyclomatic complexity, lines of code | `structural_metrics.csv` |
| `structural_visualisation.py` | Histograms, box plots and scatter plots of those changes | `plots_c_structural/` |
| `magnitude_metric.py` | **Semantic** similarity (CodeBERT embeddings) and **token** similarity (BLEU) between the old and new code | `magnitude_metrics.csv` |
| `magnitude_visualisation.py` | Semantic vs token similarity | `plots_d_magnitude/` |
| `classes.py` | Labels each fix "Minor" or "Major" by each metric, and checks whether the two agree | `classification.csv` |

## Run it

```bash
pip install pandas radon sentence-transformers sacrebleu torch matplotlib
```

Copy `diff1.csv` from Lab 2 into this folder, set `repo` at the top of `structural.py` and `magnitude_metric.py` to your Optuna clone, then run `structural.py`, `magnitude_metric.py` and `classes.py` in that order.
