import requests
import pandas as pd
import time

MODELS = [
    "tinyllama",
    "phi",
    "qwen2:0.5b"
]

prompts_df = pd.read_csv("prompts.csv")

results = []

def run_model(model, prompt):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]

for model in MODELS:

    print(f"\nRunning model: {model}")

    for _, row in prompts_df.iterrows():

        prompt = row["prompt"]
        category = row["category"]

        print(f"Prompt: {prompt}")

        start = time.time()

        output = run_model(model, prompt)

        end = time.time()

        latency = end - start

        results.append({
            "model": model,
            "category": category,
            "prompt": prompt,
            "response": output,
            "latency": latency
        })

df = pd.DataFrame(results)

df.to_csv("results.csv", index=False)

print("\nBenchmark Complete.")