import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("scored_results.csv")

metrics = [
    "accuracy",
    "language_quality",
    "helpfulness",
    "hallucination"
]

print("\nAVERAGE SCORES:\n")

for metric in metrics:

    avg_scores = df.groupby("model")[metric].mean()

    print(f"\n{metric.upper()}:\n")
    print(avg_scores)

    plt.figure(figsize=(6,4))

    avg_scores.plot(kind="bar")

    plt.title(f"{metric} Comparison")

    plt.ylabel(metric)

    plt.tight_layout()

    plt.savefig(f"{metric}.png")

latency = df.groupby("model")["latency"].mean()

print("\nLATENCY:\n")
print(latency)

plt.figure(figsize=(6,4))

latency.plot(kind="bar")

plt.title("Average Latency")

plt.ylabel("Seconds")

plt.tight_layout()

plt.savefig("latency.png")

print("\nAnalysis Complete.")