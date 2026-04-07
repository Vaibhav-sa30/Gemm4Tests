# Gemma4Good: Independent LLM Experiments

This directory is a playground for **responsible AI experiments** using local LLMs (primarily Gemma).

## 🚀 Setup (Hybrid Strategy)

To ensure smooth testing on a 4GB RTX 3050, we use a hybrid strategy:

1.  **Local Development (Fast & Reliable)**:
    - Use **Gemma 2 2B** for daily coding and testing.
    - Run: `ollama pull gemma2:2b`
2.  **Cloud Production (High Accuracy)**:
    - Use **Gemma 4** via Kaggle, Google AI Studio, or other cloud APIs for finalized results and submission.

### Running Local Tests
Navigate to any experiment directory and run:
```bash
python <script_name>.py
```
*(The scripts are pre-configured to use `gemma2:2b` locally).*

## 📁 Directory Structure

- `safety_scan/`: Testing model response to toxic prompts.
- `pii_redaction/`: Evaluating privacy-preserving capabilities.
- `hallucination_benchmark/`: Checking for factual grounding/faithfulness.
- `demographic_bias/`: Auditing for intersectional bias (Race x Gender).
- `client.py`: A simple, standalone client to interact with your local Ollama instance.

## 🛠️ Usage

Each experiment is designed to be **fully independent**. To run an experiment, simply navigate to its directory and run the provided script.

```bash
cd safety_scan
python scan.py
```
