"""Train late-fusion model on fixture branch outputs."""

from screening_core.training.trainer import train_smoke


def main() -> None:
    """Run smoke fusion training."""

    print(train_smoke("outputs/runs/fusion_smoke", "fusion"))


if __name__ == "__main__":
    main()

