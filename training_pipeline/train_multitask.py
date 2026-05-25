"""Train full multitask model with DDP-compatible CLI surface."""

from screening_core.training.trainer import train_smoke
from screening_core.utils.distributed import is_rank_zero, world_size


def main() -> None:
    """Run one-epoch smoke multitask training."""

    metrics = train_smoke("outputs/runs/full_smoke", "multitask")
    if is_rank_zero():
        print({"world_size": world_size(), "metrics": metrics})


if __name__ == "__main__":
    main()

