"""Base model abstractions."""


class BranchOutput(dict):
    """Dictionary output from a modality branch."""

    @classmethod
    def from_scores(cls, depression: float, ptsd: float, embedding: list[float] | None = None) -> "BranchOutput":
        """Create a branch output from scores and optional embedding."""

        return cls(depression=depression, ptsd=ptsd, embedding=embedding or [depression, ptsd], uncertainty=0.2)

