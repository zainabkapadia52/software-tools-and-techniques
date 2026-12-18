# Lab 4: Diff Algorithms on Open-Source Repositories

Lab 4 of Software Tools & Techniques: does the diff algorithm matter? Git can compute diffs with several algorithms. This lab compares **Myers** (the default) and **histogram** on every file change in three Android/Java projects: [OkHttp](https://github.com/square/okhttp), [Picasso](https://github.com/square/picasso) and [Lottie Android](https://github.com/airbnb/lottie-android).

| Script | What it does | Output |
|---|---|---|
| `extract.py` | Walks each repo with PyDriller and records the Myers and histogram diff of every modified file (skipping binaries) | `diff_dataset_raw.csv` |
| `discrepancy.py` | Ignoring whitespace, flags the changes where the two diffs differ | `diff_analysis.csv` |
| `stats.py` | Mismatch rates by file category (source, test, build, docs), extension, change size, repo and commit | `plots/` |

## Run it

```bash
pip install pydriller pandas matplotlib
git clone https://github.com/square/okhttp
git clone https://github.com/square/picasso
git clone https://github.com/airbnb/lottie-android
```

Set the paths in the `repos` list at the top of `extract.py`, then run `extract.py`, `discrepancy.py` and `stats.py`.
