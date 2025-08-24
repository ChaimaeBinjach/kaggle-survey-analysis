# data_cleaning.py
import pandas as pd

def clean_data(df):
    """
    Clean the Kaggle Survey dataset.
    
    Steps included:
    1. Remove duplicate rows to avoid repeated entries.
    2. Drop rows with missing critical information (like Gender or Job role).
    3. Standardize text columns by stripping extra spaces.
    4. Normalize gender values to consistent categories.
    
    Args:
        df (pd.DataFrame): Raw survey dataset
    
    Returns:
        pd.DataFrame: Cleaned dataset
    """

    # 1️⃣ Remove duplicate rows
    df = df.drop_duplicates()

    # 2️⃣ Identify critical columns that must not have missing values
    critical_columns = []
    if 'Q2' in df.columns:  # Gender column
        critical_columns.append('Q2')
    if 'Q5' in df.columns:  # Job role column
        critical_columns.append('Q5')

    # Drop rows where critical info is missing
    df = df.dropna(subset=critical_columns)

    # 3️⃣ Standardize all text columns: strip extra spaces and ensure consistent string type
    text_cols = df.select_dtypes(include='object').columns
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()

    # 4️⃣ Normalize gender column to consistent categories
    if 'Q2' in df.columns:
        gender_map = {
            "Male": "Male", "Man": "Male",
            "Female": "Female", "Woman": "Female",
            "Nonbinary": "Non-binary",
            "Non-Binary, Genderqueer, Or Gender Non-Conforming": "Non-binary",
            "A Different Identity": "Non-binary"
        }
        # Map raw values to normalized categories, fill missing or unknown as 'Prefer Not To Say'
        df['Q2'] = df['Q2'].map(gender_map).fillna("Prefer Not To Say")

    # Return the cleaned DataFrame
    return df
