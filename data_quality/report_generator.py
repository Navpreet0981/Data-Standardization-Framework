from datetime import datetime
import pandas as pd


def generate_html_report(
    df: pd.DataFrame,
    validation_result: dict,
    output_path: str
):
    total_rows = len(df)
    invalid_rows = (df["data_quality_status"] == "INVALID").sum()

    rows = ""
    for error in validation_result["errors"]:
        rows += f"""
        <tr>
            <td>{error['column']}</td>
            <td>{error['issue']}</td>
        </tr>
        """

    html_content = f"""
    <html>
    <head>
        <title>Data Quality Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            h1 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; }}
            th {{ background-color: #f4f4f4; }}
            .summary {{ margin-bottom: 20px; }}
            .invalid {{ color: red; }}
            .valid {{ color: green; }}
        </style>
    </head>
    <body>
        <h1>Data Quality Report</h1>

        <div class="summary">
            <p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p><strong>Total Records:</strong> {total_rows}</p>
            <p><strong>Invalid Records:</strong>
                <span class="invalid">{invalid_rows}</span>
            </p>
            <p><strong>Overall Status:</strong>
                <span class="{'valid' if validation_result['success'] else 'invalid'}">
                    {"PASS" if validation_result['success'] else "FAIL"}
                </span>
            </p>
        </div>

        <h2>Validation Issues</h2>
        <table>
            <tr>
                <th>Column</th>
                <th>Issue</th>
            </tr>
            {rows if rows else "<tr><td colspan='2'>No issues detected</td></tr>"}
        </table>

    </body>
    </html>
    """

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
