"""Calibrate model outputs."""

from screening_core.training.calibration import save_temperature


def main() -> None:
    """Save default calibration parameters."""

    print(save_temperature("outputs/exported_bundle/calibration.json", 1.0))


if __name__ == "__main__":
    main()

