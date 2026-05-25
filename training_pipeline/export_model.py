"""Export a model bundle for inference."""

from screening_core.training.export import export_bundle


def main() -> None:
    """Export the smoke inference bundle."""

    print(export_bundle())


if __name__ == "__main__":
    main()

