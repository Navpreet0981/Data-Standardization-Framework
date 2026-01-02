import json
from pathlib import Path


def load_schema(schema_path: str) -> dict:
    path = Path(schema_path)

    if not path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")

    try:
        with open(path, "r", encoding="utf-8") as f:
            schema = json.load(f)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON schema: {exc}")

    return schema
