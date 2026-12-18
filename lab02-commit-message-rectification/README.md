# Lab 2: Commit Message Rectification for Bug-Fixing Commits

Lab 2 of Software Tools & Techniques: mining bug-fix commits from the [Optuna](https://github.com/optuna/optuna) repository and checking how well commit messages describe the code change.

## Pipeline

| Step | Script | What it does | Output |
|---|---|---|---|
| 1 | `extract.py` | Walks Optuna's history with PyDriller and keeps commits whose messages match bug-fix keywords (fix, crash, regression, leak…) | `commits1.csv` |
| 2 | `diff.py` | For each changed file, gets the diff and asks two models for a message: `mamiksik/CommitPredictorT5` (LLM inference of the fix type) and `SEBIS/code_trans_t5_base_commit_generation` (a "rectifier" that rewrites the message) | `diff1.csv` |
| 3 | `evaluate.py` | Scores how well each message matches its diff, using CodeBERT embeddings and cosine similarity: developer message, LLM inference and rectified message | `similarity_results1.csv` |
| 4 | `visualisation.py` | Plots the similarity scores | charts |

## Run it

```bash
pip install pydriller transformers torch sentence-transformers pandas matplotlib
git clone https://github.com/optuna/optuna
```

Set the `repo` path at the top of `extract.py` and `diff.py` to your Optuna clone, then run the scripts in the order above.
