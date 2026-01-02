import pandas as pd


def validate_dataframe(df: pd.DataFrame, schema: dict) -> dict:
    errors = []

    for column, rules in schema["columns"].items():

        # Column existence
        if rules.get("required", False) and column not in df.columns:
            errors.append({
                "column": column,
                "issue": "Missing required column"
            })
            continue

        if column not in df.columns:
            continue

        series = df[column]

        # Null check
        if rules.get("required", False):
            null_count = series.isnull().sum()
            if null_count > 0:
                errors.append({
                    "column": column,
                    "issue": f"{null_count} null values"
                })

        # Type validation
        if rules["type"] == "integer":
            invalid = ~series.dropna().apply(lambda x: str(x).isdigit())
            if invalid.any():
                errors.append({
                    "column": column,
                    "issue": "Invalid integer values"
                })

        elif rules["type"] == "float":
            invalid = pd.to_numeric(series, errors="coerce").isnull() & series.notnull()
            if invalid.any():
                errors.append({
                    "column": column,
                    "issue": "Invalid float values"
                })

        elif rules["type"] == "date":
            invalid = pd.to_datetime(series, errors="coerce").isnull() & series.notnull()
            if invalid.any():
                errors.append({
                    "column": column,
                    "issue": "Invalid date format"
                })

        # Range validation
        if "min" in rules:
            numeric = pd.to_numeric(series, errors="coerce")
            if (numeric < rules["min"]).any():
                errors.append({
                    "column": column,
                    "issue": f"Values below minimum {rules['min']}"
                })

    return {
        "success": len(errors) == 0,
        "errors": errors
    }
