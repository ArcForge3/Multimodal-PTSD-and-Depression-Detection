"""Uvicorn service entrypoint."""


def main() -> None:
    """Run the FastAPI app with uvicorn."""

    import uvicorn

    uvicorn.run("inference.app.main:app", host="0.0.0.0", port=8000, reload=False)


if __name__ == "__main__":
    main()

