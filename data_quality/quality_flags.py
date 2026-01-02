def flag_invalid_records(df, validation_result):
    """
    Adds a data_quality_status column to flag invalid rows.
    """
    df = df.copy()
    df["data_quality_status"] = "VALID"

    if not validation_result["errors"]:
        return df

    for error in validation_result["errors"]:
        column = error["column"]
        if column in df.columns:
            df.loc[df[column].isnull(), "data_quality_status"] = "INVALID"

    return df
