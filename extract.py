import re, csv, subprocess
from pydriller import Repository

repo= "/Users/zainab/optuna"
dst= "commits1.csv"

#regex for detetcing bug-fix commits
bug_def = re.compile(
    r"\b("
    r"fix|fixed|fixes|bug|crash|solve|solves|resolved?|issue|regression|"
    r"fallback|assert|assertion|coverity|reproducible|stack[- ]?trace|"
    r"steps?[- ]?to[- ]?reproduce|broken|failure|fail|npe|null|segfault|"
    r"leak|overflow|underflow|hang|freeze|problem|workaround|break|stop|"
    r"differential[- ]?testing|testcase"
    r")\b",
    re.IGNORECASE,
)

#extra filtering to avoid false positive
extra= re.compile(r"\b(doc|docs|documentation|readme|typo|spelling|comment)s?\b", re.IGNORECASE)


#filtering for bug fix commits
def is_bug_fix_message(msg: str | None) -> bool:
    if not msg: 
        return False
    if not bug_def.search(msg): 
        return False
    if re.search(r"\b(bump|release|version)\b", msg, re.I):
        return False
    if re.search(r"\brevert\b", msg, re.I) and not bug_def.search(msg): 
        return False
    if extra.search(msg) and not re.search(r"code|crash|null|assert|leak|segfault|cve|regression|failure|bug|issue", msg, re.I): 
        return False
    return True

#List files changed in a merge commit across parents
def files_mergecommit(repo: str, commit_hash: str) -> list[str]:
    cmd = ["git", "-C", repo, "show", "-m", "--name-only", "--pretty=", commit_hash]
    cp = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if cp.returncode != 0:
        return []
    paths = [ln.strip() for ln in cp.stdout.splitlines() if ln.strip() and not ln.startswith("commit ")]
    return sorted({p for p in paths})

repo_obj = Repository(repo, order="reverse")
with open(dst, "w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(
        f,
        fieldnames=["Hash", "Message", "Hashes of parents", "Is a merge commit?", "List of modified files"],
    )
    wr.writeheader()

    for c in repo_obj.traverse_commits():
        msg = c.msg or ""

        #debug check for if there r any merge commits there in the repo
        # if len(c.parents) > 1:
        #     print("MERGE COMMIT FOUND:", c.hash, c.parents, c.merge)
        if not is_bug_fix_message(msg):
            continue
        if c.merge:
                files = files_mergecommit(repo, c.hash)
        else:
            files = []
            for mf in c.modified_files:
                newp, oldp = mf.new_path, mf.old_path
                if newp: 
                    files.append(newp)
                if oldp and oldp != newp: 
                    files.append(oldp)
            files = sorted(set(files))

        wr.writerow({
            "Hash": c.hash,
            "Message": msg.strip(),
            "Hashes of parents": ";".join(c.parents),
            "Is a merge commit?": c.merge,
            "List of modified files": ";".join(files),
        })


print(f"Saved {dst}")