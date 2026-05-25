# Inference

Use `python -m inference.batch_infer` for batch scoring or `uvicorn inference.app.main:app` for the API. The report endpoint always runs safety gating before LLM generation.

