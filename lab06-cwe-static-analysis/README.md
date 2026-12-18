# Lab 6: Evaluating Vulnerability Analysis Tools with the CWE Top 25

Do different static analysis tools find the same kinds of weaknesses? This project runs C/C++ analysers on three open-source libraries, maps every finding to a CWE, and compares the tools by how much of the **CWE Top 25** they cover and how much their findings overlap.

- **Tools:** Flawfinder, Cppcheck and Clang `scan-build`
- **Projects analysed:** libgit2, libsndfile, nghttp2

## Pipeline

| Step | Script | Output |
|---|---|---|
| 1. Run every tool on every project | `run_vul.py` | raw reports in `results_cpp/`, merged into `consolidated_cpp.csv` |
| 2. Aggregate findings per tool, project and CWE | `aggregate.py` | `aggregated_findings.csv` |
| 3. Compare tools | `analysis.py` | charts and tables in `res/` |

`analysis.py` produces:
- Top-25 CWE coverage per tool (`res/tool_top25_coverage.png`)
- CWE coverage stacked by tool (`res/tool_cwe_coverage_stacked.png`)
- Pairwise IoU (overlap) of the CWE sets found by each tool, overall and per project (`res/iou_matrix_overall.png`, `res/per_project_iou/`)

## Run it

Install `flawfinder`, `cppcheck` and `clang` (for `scan-build`), plus `pip install pandas matplotlib`. Clone the three projects into `repos_cpp/`, then:

```bash
python3 run_vul.py
python3 aggregate.py
python3 analysis.py
```
