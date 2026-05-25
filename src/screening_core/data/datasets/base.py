"""Base dataset adapter."""


class BaseDatasetAdapter:
    """Base adapter for public and internal datasets."""

    name = "base"

    def validate(self) -> bool:
        """Validate adapter configuration."""

        return True

