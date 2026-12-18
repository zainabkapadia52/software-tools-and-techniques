import pandas as pd
import matplotlib.pyplot as plt

# Load the similarity results
df = pd.read_csv("similarity_results.csv")

# Map columns to each RQ
categories = {
    "Developer (RQ1)": df["sim_dev"],
    "LLM (RQ2)": df["sim_llm"],
    "Rectifier (RQ3)": df["sim_rect"]
}

# 1. Bar Chart - Average Similarity
avg_scores = {k: v.mean() for k, v in categories.items()}
plt.figure(figsize=(6,4))
plt.bar(avg_scores.keys(), avg_scores.values(), color=["skyblue", "orange", "green"])
plt.ylabel("Average Similarity")
plt.title("Average Similarity across Developer, LLM, and Rectifier")
plt.ylim(0, 1)
for i, v in enumerate(avg_scores.values()):
    plt.text(i, v+0.01, f"{v:.3f}", ha="center")
plt.show()

# 2. Bar Chart - Hit Rates
thresholds = {"Developer (RQ1)": 0.90, "LLM (RQ2)": 0.80, "Rectifier (RQ3)": 0.85}
hit_rates = {k: (categories[k] >= t).mean()*100 for k, t in thresholds.items()}

plt.figure(figsize=(6,4))
plt.bar(hit_rates.keys(), hit_rates.values(), color=["skyblue", "orange", "green"])
plt.ylabel("Hit Rate (%)")
plt.title("Hit Rate across Developer, LLM, and Rectifier")
plt.ylim(0, 110)
for i, v in enumerate(hit_rates.values()):
    plt.text(i, v+1, f"{v:.2f}%", ha="center")
plt.show()

# 3. Boxplot - Distribution of Similarity Scores
plt.figure(figsize=(7,5))
plt.boxplot(categories.values(), labels=categories.keys(), patch_artist=True,
            boxprops=dict(facecolor="lightgray"))
plt.ylabel("Similarity")
plt.title("Distribution of Similarity Scores")
plt.ylim(0, 1)
plt.show()
