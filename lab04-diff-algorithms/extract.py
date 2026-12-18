#!/usr/bin/env python3
"""
Part (c): Run PyDriller on selected repos and dump a consolidated CSV
with plain-text diffs from Myers and Histogram algorithms.

Output: diff_dataset_raw.csv
"""

import os
import re
import csv
import subprocess
from typing import List
from pydriller import Repository

repos: List[str] = [
    "/Users/zainab/okhttp",
    "/Users/zainab/picasso",
    "/Users/zainab/lottie-android",
]
dst= "diff_dataset_raw.csv"
exts = {
    ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp",
    ".zip", ".jar", ".7z", ".tar", ".gz",
    ".pdf", ".ico",
    ".class", ".o", ".so", ".dll", ".a"
}

def is_probably_binary(path: str) -> bool:
    _, ext = os.path.splitext(path or "")
    return ext.lower() in exts

header = [
    "repository_name", "old_file_path", "new_file_path", "commit_SHA",
    "parent_commit_SHA", "commit_message", "diff_myers", "diff_hist"
]

with open(dst, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(header)

    five_mb = 5 * 1024 * 1024
    next_report_at = five_mb

    for repo_path in repos:
        repo_name = os.path.basename(repo_path.rstrip(os.sep))
        print(f"[c] Processing: {repo_name}")

        try:
            for commit in Repository(repo_path).traverse_commits():
                if not commit.parents:
                    continue
                parent_sha = commit.parents[0]

                for mod in commit.modified_files:
                    file_path = mod.new_path or mod.old_path
                    if not file_path or is_probably_binary(file_path):
                        continue

                    myers_args = [
                        "git", "-C", repo_path, "diff", "--diff-algorithm=myers", "--no-color",
                        parent_sha, commit.hash, "--", file_path
                    ]
                    hist_args = [
                        "git", "-C", repo_path, "diff", "--diff-algorithm=histogram", "--no-color",
                        parent_sha, commit.hash, "--", file_path
                    ]

                    myers = subprocess.run(myers_args, capture_output=True, text=True, errors="ignore").stdout
                    hist  = subprocess.run(hist_args,  capture_output=True, text=True, errors="ignore").stdout

                    w.writerow([
                        repo_name, mod.old_path, mod.new_path,
                        commit.hash, parent_sha, (commit.msg or "").strip(),
                        myers, hist
                    ])

                    if f.tell() >= next_report_at:
                        print(f"    CSV ≈ {f.tell()/(1024*1024):.2f} MB")
                        next_report_at += five_mb

        except Exception as e:
            print(f"    Skipped {repo_name} due to error: {e}")

print(f"[c] Done. Wrote {dst}")
