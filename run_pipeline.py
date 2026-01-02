from data_quality.loader import load_csv
from data_quality.schema_loader import load_schema
from data_quality.validator import validate_dataframe
from data_quality.standardizer import standardize_dates, standardize_numeric
from data_quality.quality_flags import flag_invalid_records
from data_quality.report_generator import generate_html_report


if __name__ == "__main__":
    df = load_csv("data/raw_data.csv")
    schema = load_schema("config/schema.json")

    raw_validation = validate_dataframe(df, schema)

    df = standardize_dates(df, "date_of_birth")
    df = standardize_numeric(df, "salary")

    final_validation = validate_dataframe(df, schema)

    df = flag_invalid_records(df, final_validation)

    generate_html_report(
        df,
        final_validation,
        "reports/data_quality_report.html"
    )

    print("Data quality report generated: reports/data_quality_report.html")
