# import pandas as pd
# import re

# def add_discrepancy(csv_file):
#     """Reads a diff CSV, adds a Discrepancy column, and overwrites the same file."""
#     df = pd.read_csv(csv_file)

#     def normalize_diff(diff_text):
#         return "\n".join(
#             [re.sub(r"\s+", "", line) for line in str(diff_text).splitlines() if line.strip()]
#         )

#     # Normalize and compare
#     df["norm_myers"] = df["diff_myers"].apply(normalize_diff)
#     df["norm_hist"]  = df["diff_hist"].apply(normalize_diff)

#     df["Discrepancy"] = df.apply(
#         lambda row: "Yes" if row["norm_myers"] != row["norm_hist"] else "No", axis=1
#     )

#     # Drop helper cols before saving
#     df = df.drop(columns=["norm_myers", "norm_hist"])

#     # Overwrite the same file
#     df.to_csv(csv_file, index=False)
#     print(f"Updated {csv_file} with Discrepancy column. Total rows: {len(df)} | Discrepancies: {(df['Discrepancy'] == 'Yes').sum()}")

# # ---- Run for each repo ----
# add_discrepancy("diff_analysis_okhttp.csv")
# add_discrepancy("diff_analysis_picasso.csv")
# add_discrepancy("diff_analysis_lottie.csv")


import re
import pandas as pd

df = pd.read_csv("diff_dataset_raw.csv")
dst = "diff_analysis.csv"

def normalize(diff_text: str) -> str:
    if diff_text is None:
        return ""
    return "\n".join(
        re.sub(r"\s+", "", line)
        for line in str(diff_text).splitlines()
        if line.strip()
    )
df["norm_myers"] = df["diff_myers"].apply(normalize)
df["norm_hist"]  = df["diff_hist"].apply(normalize)

df["Discrepancy"] = df.apply(
    lambda r: "Yes" if r["norm_myers"] != r["norm_hist"] else "No",
    axis=1
)

df = df.drop(columns=["norm_myers", "norm_hist"])
df.to_csv(dst, index=False)

print(f"[d] Wrote {dst} | rows={len(df)} | discrepancies={(df['Discrepancy']=='Yes').sum()}")
