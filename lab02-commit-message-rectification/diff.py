import os
import csv
import torch
from pydriller import Repository
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

os.environ["TOKENIZERS_PARALLELISM"] = "false"
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
print("Running on:", device)

MODELS = {
    "inference": {
        "name": "mamiksik/CommitPredictorT5",
        "tokenizer": None,
        "model": None,
    },
    "rectifier": {
        "name": "SEBIS/code_trans_t5_base_commit_generation",
        "tokenizer": None,
        "model": None,
    }
}

for key, cfg in MODELS.items():
    tok = AutoTokenizer.from_pretrained(cfg["name"], use_fast=False)
    mdl = AutoModelForSeq2SeqLM.from_pretrained(cfg["name"]).to(device)
    MODELS[key]["tokenizer"] = tok
    MODELS[key]["model"] = mdl
    print(f"Loaded {key} model: {cfg['name']}")

def fix_type(diff: str) -> str:
    tok = MODELS["inference"]["tokenizer"]
    mdl = MODELS["inference"]["model"]
    inputs = tok(diff[:3000], return_tensors="pt", truncation=True,max_length=2048).to(device)
    with torch.no_grad():
        out = mdl.generate(inputs["input_ids"], max_new_tokens=8,  num_beams=3)
    return tok.decode(out[0], skip_special_tokens=True).strip().lower() or "unknown"

def rectify_message(diff: str, src_before: str, src_after: str, human_msg: str, llm_guess: str) -> str:
    tok = MODELS["rectifier"]["tokenizer"]
    mdl = MODELS["rectifier"]["model"]

    prompt = f"""
    You are refining commit messages to make them concise and bug-focused.  
    Given the diff, optional before/after source code, the original commit message, 
    and a model's guess of the fix type, generate a new commit message.

    Constraints:
    - Maximum 12 words
    - Use imperative style (e.g., "Prevent crash on login")
    - Highlight the main bug fix or change in behavior
    - Avoid vague verbs like "update", "fix", "change", "modify"
    - Prefer technical descriptions (e.g., "handle null pointer", "prevent overflow", "remove duplicate call")

    Context:
    Original message: {human_msg or "N/A"}
    Model inference: {llm_guess or "N/A"}

    Before code:
    {src_before[:1500] if src_before else "N/A"}

    After code:
    {src_after[:1500] if src_after else "N/A"}

    Diff:
    {diff[:2000] if diff else "N/A"}

    Refined commit message:"""

    inputs = tok(prompt, return_tensors="pt", max_length=1024, truncation=True).to(device)
    with torch.no_grad():
        out = mdl.generate(inputs["input_ids"], max_length=20,num_beams=5, early_stopping=True)
    msg = tok.decode(out[0], skip_special_tokens=True).strip()
    return msg if msg else f"refactor {human_msg}"


def process_commits(repo, commits_csv, output_csv):
    with open(commits_csv, "r", encoding="utf-8") as infile, \
         open(output_csv, "w", newline="", encoding="utf-8") as outfile:

        reader = csv.DictReader(infile)
        writer = csv.writer(outfile)
        writer.writerow([
            "Hash", "Message", "Filename", 
            "Source Code (before)", "Source Code (current)", "Diff", 
            "LLM Inference (fix type)", "Rectified Message"
        ])

        for i, row in enumerate(reader, 1):
            print(f"Commit {i}: {row['Hash']}")
            try:
                for commit in Repository(repo, single=row['Hash']).traverse_commits():
                    for mf in commit.modified_files:
                        filename = mf.new_path or mf.old_path or "unknown"
                        src_before = mf.source_code_before or ""
                        src_after = mf.source_code or ""
                        diff = mf.diff or ""

                        llm_type = fix_type(diff)
                        rect_msg = rectify_message(diff, src_before, src_after,row['Message'], llm_type)

                        writer.writerow([
                            row['Hash'], row['Message'], filename,
                            src_before.replace("\n", "\\n"),
                            src_after.replace("\n", "\\n"),
                            diff.replace("\n", "\\n"),
                            llm_type, rect_msg
                        ])
            except Exception as e:
                print(f"Error at commit {row['Hash'][:8]}: {e}")

    print("Saved results to:", output_csv)

repo="/Users/zainab/optuna"
inp="commits1.csv"
out="diff1.csv"

process_commits(repo,inp, out)
