def validate_dataframe(df):

    issues = []

    if df.empty:
        issues.append("Dataset is empty")

    nulls = df.isnull().sum().sum()

    if nulls > 0:
        issues.append(f"Dataset contains {nulls} missing values")

    duplicates = df.duplicated().sum()

    if duplicates > 0:
        issues.append(f"Dataset contains {duplicates} duplicate rows")

    return issues