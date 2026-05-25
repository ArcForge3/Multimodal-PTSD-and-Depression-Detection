# Multimodal PTSD and Depression Screening MVP

This repository is a production-style MVP scaffold for a clinician-supervised PTSD and depression screening system. It is a screening and decision-support project, not a diagnostic engine and not an employment or applicant-ranking tool.

The default implementation uses mocked paths, fixture data, lightweight model code, and a mock report client. Real datasets, pretrained weights, OpenFace, openSMILE, OpenAI calls, and exported checkpoints are configured through environment variables and are never hardcoded.

## Work In Progress: Repository Transition

This project was originally hosted under my university GitHub account associated with `sarnobat@usc.edu`. Due to university account access policies, I no longer have access to that account, so I am migrating the project into this repository in chunks.

During this transition, some code, paths, scripts, or documentation may fail or reference incomplete migration state. I am actively working through those issues. This WIP notice will be removed once the project is fully functional in its new home. Apologies for any temporary inconvenience.

## What Is Included

- Clinical scoring for PHQ-9, PHQ-8, PC-PTSD-5, PCL-5, and PCL-C compatibility.
- Manifest validation with person-level split checks.
- Mockable preprocessing for transcripts, ASR, diarization, media extraction, audio features, video features, QC, and feature caching.
- Lightweight branch models and late fusion model interfaces.
- Training CLIs for preprocessing, unimodal training, fusion training, multitask training, calibration, evaluation, export, and full orchestration.
- FastAPI inference app with health, version, score, report, and preprocess endpoints.
- Safety gates that block LLM report generation for self-harm, suicidality, invalid consent, and missing mandatory instruments.
- Mock LLM reporting by default, with an OpenAI Responses API wrapper ready for configured use.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
make test
make smoke-train
make smoke-infer
```

Run the API locally:

```bash
uvicorn inference.app.main:app --reload
```

## Important Safety Boundary

Generated reports explain structured screening outputs only. They must not diagnose PTSD, depression, or any other condition. If the safety gate detects positive PHQ-9 item 9, self-harm language, imminent-risk language, missing mandatory instruments, or invalid consent, report generation is blocked and a fixed human-review escalation message is returned.

## Configuration

Use `.env.example` and `configs/paths.mock.yaml` as templates for local paths. The repository defaults to placeholders for all protected or external resources.

OpenAI defaults:

- `OPENAI_REPORT_MODEL=gpt-5.5`
- `OPENAI_REPORT_REVIEW_MODEL=gpt-5.4-mini`
- `OPENAI_ASR_MODEL=gpt-4o-transcribe-diarize`
- `LLM_MOCK_MODE=true`

## Repository Layout

```text
configs/              Configuration files and JSON schemas
src/screening_core/   Shared scoring, preprocessing, modeling, training, inference, and reporting code
training_pipeline/    Training command modules
inference/            Batch inference and FastAPI app
scripts/              Smoke and helper scripts
tests/                Unit and integration tests with fixtures
deployment/           Docker and Kubernetes placeholders
mlops/                Monitoring and registry notes
docs/                 Architecture, contracts, safety, and operations docs
```

