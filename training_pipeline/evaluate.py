"""Evaluate exported or trained artifacts."""

from screening_core.training.evaluator import evaluate_smoke


def main() -> None:
    """Print deterministic evaluation metrics."""

    print(evaluate_smoke())


if __name__ == "__main__":
    main()

