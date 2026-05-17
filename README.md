# Robust Multilingual Security Gateway for LLM Applications: A Hybrid Defense-in-Depth Architecture

This repository contains the final project for the AI Lab (FA24-BCS-050). It implements a comprehensive, hybrid security gateway designed as a pre-model proxy to protect Large Language Models (LLMs) from adversarial prompt injections, jailbreaks, and data leakage.

## Core Features
* **Hybrid Detection Engine**: Combines $O(1)$ rule-based keyword filtering with a Machine Learning semantic detector (TF-IDF + Logistic Regression) to catch zero-day paraphrased attacks.
* **Multilingual Robustness**: Dynamically evaluates injections across English, Urdu, and Korean scripts.
* **Presidio Anonymization**: Utilizes customized Microsoft Presidio recognizers to detect and mask regional Pakistani data (CNIC, local phone formats) and developer secrets (API keys).
* **High Performance**: Built on asynchronous FastAPI, achieving 95.5\% accuracy with a sub-30ms execution latency.

## Architecture
The gateway acts as an independent middleware proxy. Upon receiving a user prompt, it processes the text through:
1. Language detection and sanitization.
2. Parallel hybrid evaluation (Rule + Semantic ML).
3. Context-aware PII extraction and masking via Presidio.
4. Final policy evaluation (ALLOW, MASK, or BLOCK).
5. Comprehensive JSONL audit logging.

## Installation & Usage
1. Clone this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```
