"""Internal prospective dataset adapter."""

from screening_core.data.datasets.base import BaseDatasetAdapter


class InternalDatasetAdapter(BaseDatasetAdapter):
    """Adapter for prospectively collected internal sessions."""

    name = "internal_session"

