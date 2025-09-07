import pandas as pd
from sentence_transformers import SentenceTransformer, util

# commits_csv = "diffanalysis.csv"
commits_csv = "diff1.csv"
df = pd.read_csv(commits_csv)
model = SentenceTransformer("microsoft/codebert-base")

# Function to compute cosine similarity
def compute_similarity(text1, text2):
    if pd.isna(text1) or pd.isna(text2) or not text1.strip() or not text2.strip():
        return 0.0
    embeddings = model.encode([text1, text2], convert_to_tensor=True)
    cos_sim = util.pytorch_cos_sim(embeddings[0], embeddings[1]).item()
    return (cos_sim + 1) / 2  

print("Columns available:", df.columns.tolist())


# RQ1: Developer message similarity
df["sim_dev"] = df.apply(lambda row: compute_similarity(row["Diff"], row["Message"]), axis=1)

# RQ2: LLM inference similarity
df["sim_llm"] = df.apply(lambda row: compute_similarity(row["Diff"], row["LLM Inference (fix type)"]), axis=1)

# RQ3: Rectifier similarity
df["sim_rect"] = df.apply(lambda row: compute_similarity(row["Diff"], row["Rectified Message"]), axis=1)


thresh = {
    "sim_dev": 0.9,   
    "sim_llm": 0.85,   
    "sim_rect": 0.8   
}

def summarize(colname):
    threshold = thresh[colname]
    avg = df[colname].mean()
    hit_rate = (df[colname] >= threshold).mean() * 100
    print(f"{colname}:")
    print(f"  Threshold = {threshold}")
    print(f"  Average similarity = {avg:.4f}")
    print(f"  Hit rate (>= {threshold}) = {hit_rate:.2f}%\n")

print(f"Total commits: {len(df)}")
for col in ["sim_dev", "sim_llm", "sim_rect"]:
    summarize(col)

output_path = "similarity_results1.csv"
df.to_csv(output_path, index=False)
print("Saved results with similarity scores to:", output_path)
