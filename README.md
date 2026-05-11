# Benchmarking Lightweight Open Language Models for Multilingual Indian Tasks on Low-End Consumer Hardware

## Overview

This project benchmarks lightweight open-source language models under low-resource deployment conditions using multilingual Indian-language prompts and CPU-only local inference.

The study evaluates how smaller language models behave on basic consumer hardware when handling:
- English reasoning
- Hindi prompts
- Tamil prompts
- code-switching tasks
- basic mathematical reasoning

The benchmark was conducted locally on an Intel i3 11th generation laptop with 8GB RAM and integrated graphics using Ollama.

The project focuses on practical deployment realism rather than state-of-the-art performance.

---

## Models Tested

| Model | Parameters | Main Focus |
|---|---|---|
| TinyLlama | 1.1B | Conversational fluency |
| Phi | 2.7B | Reasoning performance |
| Qwen2 0.5B | 0.5B | Lightweight deployment |

---

## Hardware Used

- Intel i3 11th Generation CPU
- Integrated Graphics
- 8GB RAM
- CPU-only inference
- Local execution using Ollama

---

## Benchmark Categories

The benchmark includes prompts from five categories:

- English reasoning
- Hindi comprehension
- Tamil comprehension
- Code-switching
- Basic mathematics

---

## Evaluation Metrics

Each response was manually evaluated using:

- Accuracy
- Language quality
- Helpfulness
- Hallucination severity
- Latency

Scoring was performed on a 1–5 scale.

---

## Key Findings

- Phi achieved the strongest reasoning and mathematical performance.
- TinyLlama produced the most natural conversational English.
- Qwen2 0.5B was the fastest model on low-end hardware.
- All models struggled significantly with Tamil prompts.
- Code-switching caused instability across all tested models.
- Smaller models remained heavily English-centric despite multilingual support claims.

---

## Results Summary

| Model | Accuracy | Language Quality | Helpfulness | Hallucination | Latency |
|---|---|---|---|---|---|
| TinyLlama  | 2.6 | 3.8 | 2.6 | 2.8 | 12.5s |
| Phi        | 2.8 | 3.0 | 2.8 | 3.0 | 29.4s |
| Qwen2 0.5B | 1.8 | 2.6 | 1.8 | 3.6 | 5.1s |

---

## Repository Structure

```text
.
├── paper.pdf
├── benchmark.py
├── analysis.py
├── graphs.py
├── prompts.csv
├── results.csv
├── scored_results.csv
├── accuracy.png
├── hallucination.png
├── helpfulness.png
├── language_quality.png
├── latency.png
└── README.md