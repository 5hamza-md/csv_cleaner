CLEAN_EXCLUDE_STRINGS = ["N/A"]

def remove_duplicates(df):
    before = len(df)
    df = df.drop_duplicates()
    return df, f"Removed {before - len(df)} duplicates."

def handle_missing(df):
    missing = df.isna().sum().sum()
    df = df.fillna("N/A")
    return df, f"Handled {missing} missing values."

def clean_text(df):
    for col in df.select_dtypes(include=['object']).columns:
        mask = ~df[col].isin(CLEAN_EXCLUDE_STRINGS)
        df.loc[mask, col] = df.loc[mask, col].str.strip().str.lower()
    return df, "Successfully cleaned text."
