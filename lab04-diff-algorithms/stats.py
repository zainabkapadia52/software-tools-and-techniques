# lab4_plots_minimal.py
from pathlib import Path
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

inp = "diff_analysis.csv"
out = Path("plots")
out.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(inp)
disc = df["Discrepancy"].astype(str).str.strip().str.lower()
df["is_mismatch"] = disc.isin(["yes", "true", "1"])
df["fp"] = df["new_file_path"].fillna(df["old_file_path"]).astype(str)

def categorize_file(path: str) -> str:
    p = str(path).lower()
    if "test" in p:
        return "Test code"
    if p.endswith((".py", ".java", ".c", ".cpp", ".h", ".hpp",
                   ".js", ".ts", ".go", ".rb", ".swift", ".kt", ".kts")):
        return "Source code"
    if "readme" in p:
        return "README"
    if "license" in p:
        return "LICENSE"
    return "Other"

df["file_category"] = df["fp"].apply(categorize_file)

header = ("diff --git", "index ", "--- ", "+++ ", "@@")
def count_changed_lines(txt: str) -> int:
    if not isinstance(txt, str) or not txt:
        return 0
    t = 0
    for ln in txt.splitlines():
        if not ln or ln.startswith(header):
            continue
        if ln.startswith("+") or ln.startswith("-"):
            t += 1
    return t

df["change_size"] = df["diff_myers"].apply(count_changed_lines)
def bucket(n):
    if n < 50: return "Small (<50)"
    if n <= 500: return "Medium (50–500)"
    return "Large (>500)"
df["size_bucket"] = df["change_size"].apply(bucket)

color = {
    "Source code": "#4F77FF",
    "Test code":   "#FF6B6B",
    "README":      "#00C49A",
    "LICENSE":     "#FFB000",
    "Other":       "#B39CD0",
    "Small (<50)": "#6EC5FF",
    "Medium (50–500)": "#7DD36F",
    "Large (>500)": "#FF8C42",
}

def fmt(val, pct=False):
    return f"{val:.2f}%" if pct else (f"{int(val)}" if float(val).is_integer() else f"{val:.2f}")

def annotate_bars(ax, pct=False, horizontal=False):
    if horizontal:
        for p in ax.patches:
            v = p.get_width()
            ax.annotate(fmt(v, pct), (v, p.get_y() + p.get_height()/2),
                        ha="left", va="center", fontsize=9, xytext=(4,0), textcoords="offset points")
    else:
        for p in ax.patches:
            v = p.get_height()
            ax.annotate(fmt(v, pct), (p.get_x()+p.get_width()/2, v),
                        ha="center", va="bottom", fontsize=9)

def bar(series, title, ylabel, path, pct=False, colors=None):
    ax = series.plot(kind="bar", color=colors)
    plt.title(title); plt.ylabel(ylabel)
    annotate_bars(ax, pct=pct, horizontal=False)
    plt.tight_layout(); plt.savefig(path, dpi=160); plt.close()

def hbar(series, title, xlabel, path, pct=False, colors=None):
    series = series[::-1]
    ax = series.plot(kind="barh", color=colors)
    plt.title(title); plt.xlabel(xlabel)
    annotate_bars(ax, pct=pct, horizontal=True)
    plt.tight_layout(); plt.savefig(path, dpi=160); plt.close()

def lollipop(series, title, xlabel, path, color="#6E8EF7"):
    series = series[::-1]
    y = np.arange(len(series)); x = series.values
    fig, ax = plt.subplots()
    ax.hlines(y=y, xmin=0, xmax=x, linewidth=2, color=color)
    ax.plot(x, y, "o", markersize=7, color=color)
    ax.set_yticks(y, series.index.astype(str)); ax.set_title(title); ax.set_xlabel(xlabel)
    for i, v in enumerate(x):
        ax.annotate(fmt(v), (v, y[i]), xytext=(4,0), textcoords="offset points", va="center")
    plt.tight_layout(); plt.savefig(path, dpi=160); plt.close()

def donut(series, title, path, colors=None):
    vals, labels = series.values, series.index.astype(str)
    fig, ax = plt.subplots()
    wedges, _ = ax.pie(vals, labels=None, startangle=90, counterclock=False,
                       colors=colors, wedgeprops=dict(width=0.4))
    ax.legend(wedges, labels, loc="center left", bbox_to_anchor=(1, 0.5), frameon=False)
    ax.set_title(title)
    plt.tight_layout(); plt.savefig(path, dpi=160, bbox_inches="tight"); plt.close()

# Required: by file category 
order = ["Source code", "Test code", "README", "LICENSE", "Other"]
cat_total = df.groupby("file_category").size().reindex(order).dropna()
cat_mis   = df.groupby("file_category")["is_mismatch"].sum().reindex(order).fillna(0).astype(int)
cat_pct   = ((cat_mis / cat_total) * 100).round(2)

pd.DataFrame({"Total_Files": cat_total, "Mismatches": cat_mis, "Mismatch_%": cat_pct}).to_csv(out/"summary_by_category.csv")

# Plots:
hbar(cat_pct,   "Mismatch Percentage by File Category", "Mismatch (%)",
     out/"plot_mismatch_percent_by_category.png", pct=True,
     colors=[color.get(k, "#4F77FF") for k in cat_pct.index])

lollipop(cat_mis, "Mismatch Count by File Category", "# Mismatches",
         out/"plot_mismatch_count_by_category.png", color="#6E8EF7")

donut(cat_total, "Total Files by Category (Composition)",
      out/"plot_total_files_by_category.png",
      colors=[color.get(k, None) for k in cat_total.index])

#Repo comparison
if "repository_name" in df.columns:
    repo_tot = df.groupby("repository_name").size()
    repo_mis = df.groupby("repository_name")["is_mismatch"].sum()
    repo_pct = ((repo_mis / repo_tot) * 100).round(2).sort_values(ascending=False)
    bar(repo_pct, "Mismatch % by Repository", "Mismatch (%)",
        out/"plot_repo_mismatch_pct.png", pct=True)

#Directory 
df["top_dir"] = df["fp"].str.split("/").str[0]
dir_tot = df.groupby("top_dir").size()
dir_mis = df.groupby("top_dir")["is_mismatch"].sum()
dir_pct = ((dir_mis / dir_tot) * 100).round(2).sort_values(ascending=False)
hbar(dir_pct.head(10), "Mismatch % by Top Directory (Top 10)", "Mismatch (%)",
     out/"plot_directory.png", pct=True)

# File-size effect 
size_order = ["Small (<50)", "Medium (50–500)", "Large (>500)"]
size_tot = df.groupby("size_bucket").size().reindex(size_order)
size_mis = df.groupby("size_bucket")["is_mismatch"].sum().reindex(size_order).fillna(0).astype(int)
size_pct = ((size_mis / size_tot) * 100).round(2)
bar(size_pct.dropna(), "Mismatch % by Change Size", "Mismatch (%)",
    out/"plot_file_size_effect_pct.png", pct=True,
    colors=[color.get(k, "#4F77FF") for k in size_pct.dropna().index])


# Top 10 extensions by mismatch %
ext = np.where(df["fp"].str.contains(r"\."), 
               df["fp"].str.lower().str.rsplit(".", n=1).str[-1], "noext")
df["__ext"] = ext
ext_tot = df.groupby("__ext").size()
ext_mis = df.groupby("__ext")["is_mismatch"].sum()
ext_pct = ((ext_mis / ext_tot) * 100).round(2).sort_values(ascending=False).head(10)
bar(ext_pct, "Top 10 File Extensions by Mismatch %", "Mismatch (%)",
    out/"plot_top10_extensions_mismatch_pct.png", pct=True)

# Distribution of mismatches per commit and Top 10 commits
per_commit = df.groupby("commit_SHA")["is_mismatch"].sum()
ax = per_commit.plot(kind="hist", bins=range(int(per_commit.max())+2))
plt.title("Distribution of Mismatches per Commit")
plt.xlabel("# Mismatches in a Commit"); plt.ylabel("Commit Count")
plt.tight_layout(); plt.savefig(out/"plot_distribution_mismatches_per_commit.png", dpi=160); plt.close()

top10_commits = per_commit.sort_values(ascending=False).head(10)
hbar(top10_commits, "Top 10 Commits by # Mismatches", "# Mismatches",
     out/"plot_top10_commits_mismatches.png", pct=False)

print(f"Saved plots & tables to: {out.resolve()}")
