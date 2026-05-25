"""Write a demo runtime request payload."""

from screening_core.inference.batch import demo_request
from screening_core.schemas import to_dict
from screening_core.utils.io import write_json


def main() -> None:
    """Write demo payload JSON."""

    write_json("outputs/demo_payload.json", to_dict(demo_request()))
    print("outputs/demo_payload.json")


if __name__ == "__main__":
    main()

