"""Tiny name-to-object registry."""


class Registry(dict):
    """Dictionary registry with decorator registration."""

    def register(self, name: str):
        """Register an object under a name."""

        def decorator(obj):
            self[name] = obj
            return obj

        return decorator

