import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

FILES = {
    "employees": DATA_DIR / "employees.json",
    "shifts": DATA_DIR / "shifts.json",
    "assignments": DATA_DIR / "assignments.json",
}


def initialize_storage():
    DATA_DIR.mkdir(exist_ok=True)

    for file_path in FILES.values():
        if not file_path.exists():
            file_path.write_text("[]", encoding="utf-8")


def load_data(name):
    file_path = FILES[name]

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(f"{file_path.name} must contain a JSON list.")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in {file_path.name}: {error}"
        ) from error


def save_data(name, data):
    file_path = FILES[name]

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def next_id(collection):
    if not collection:
        return 1

    return max(item["id"] for item in collection) + 1
