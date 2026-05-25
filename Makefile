.PHONY: test smoke-train smoke-infer smoke-api

test:
	PYTHONPATH=src:. python3 -m pytest || PYTHONPATH=src:. python3 -m unittest discover -s tests

smoke-train:
	PYTHONPATH=src:. python3 -m training_pipeline.run_full_training --config configs/default.yaml

smoke-infer:
	PYTHONPATH=src:. python3 -m inference.batch_infer --config configs/inference/local_batch.yaml --output /tmp/ptsd_depression_predictions.jsonl

smoke-api:
	PYTHONPATH=src:. python3 -m inference.app.main
