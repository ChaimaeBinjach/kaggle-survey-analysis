# insights.py
import pandas as pd      # Used for handling tabular data (tables, rows, columns)
import numpy as np       # Used for numerical operations (like averages, NaN handling)
import re                # Regular expressions (used here to extract numbers from salary strings)
import matplotlib.pyplot as plt  # Used for making charts/plots

# -----------------------------
# 1️⃣ Helper function: Normalize gender values
# -----------------------------
def normalize_gender(gender):
    """
    Standardizes different gender responses into consistent categories.
    Example:
    - "Male", "Man" -> "Male"
    - "Female", "Woman" -> "Female"
    - "Nonbinary", "Genderqueer" -> "Non-binary"
    - Others are mapped to "Prefer Not To Say" or "Prefer To Self-Describe"
    """
    if pd.isna(gender):  # If no answer is given (NaN), set as "Prefer Not To Say"
        return "Prefer Not To Say"
    gender = str(gender).strip().lower()  # Convert to lowercase and remove extra spaces
    if gender in ["male", "man"]:
        return "Male"
    elif gender in ["female", "woman"]:
        return "Female"
    elif gender in ["non-binary", "nonbinary", "genderqueer", "gender non-conforming"]:
        return "Non-binary"
    elif "prefer to self" in gender:
        return "Prefer To Self-Describe"
    else:
        return "Prefer Not To Say"

# -----------------------------
# 2️⃣ Most popular programming language
# -----------------------------
def most_popular_language(df):
    """
    Finds the most common programming language used by survey participants.
    Q7 columns contain answers to "What programming languages do you use?"
    """
    q7_cols = [col for col in df.columns if "Q7" in col]  # Collect all columns related to Q7 (languages)
    all_langs = []
    for col in q7_cols:
        # Drop missing answers, convert to string, and clean up spaces
        all_langs.extend(df[col].dropna().astype(str).str.strip())
    # Remove invalid/empty entries
    all_langs = [lang for lang in all_langs if lang and lang.lower() != "nan"]
    if not all_langs:
        return "Not available"
    # Return the most frequent language
    return pd.Series(all_langs).value_counts().idxmax()

# -----------------------------
# 3️⃣ Top N most common jobs
# -----------------------------
def most_common_jobs(df, top_n=5):
    """
    Returns the top N most common job roles from column Q5.
    Example: Data Scientist, Student, Software Engineer, etc.
    """
    if 'Q5' not in df.columns:  # If the job role column doesn't exist, return empty
        return {}
    return df['Q5'].value_counts().head(top_n).to_dict()

# -----------------------------
# 4️⃣ Average salary
# -----------------------------
def avg_salary(df):
    """
    Extracts salary information from Q10 columns and calculates the average.
    Salaries are often given as ranges (e.g., "$10,000-$20,000").
    This function converts ranges to numbers by taking the midpoint.
    """
    q10_cols = [col for col in df.columns if "Q10" in col]
    if not q10_cols:
        return None

    # Helper function to turn salary strings into numbers
    def salary_to_number(x):
        if pd.isna(x):  # If no salary is given
            return np.nan
        match = re.findall(r"\d+", str(x).replace(",", ""))  # Extract numbers from text
        if len(match) == 2:  # If it's a range (e.g., 10,000–20,000)
            return (int(match[0]) + int(match[1])) / 2  # Take midpoint
        elif len(match) == 1:  # If only one number given
            return int(match[0])
        return np.nan  # Otherwise not valid

    salaries = pd.Series(dtype=float)
    for col in q10_cols:
        salaries = pd.concat([salaries, df[col].apply(salary_to_number)])  # Apply conversion
    avg = salaries.mean()
    return avg if not np.isnan(avg) else None

# -----------------------------
# 5️⃣ Main function: Generate insights
# -----------------------------
def generate_insights(df, plot=False):
    """
    Generates insights from the survey dataset:
    - Gender distribution
    - Top job roles
    - Most popular programming languages
    - Average salary
    Optionally creates a dashboard with 3 charts.
    """
    insights = []
    df = df.copy()  # Work on a copy of the dataset

    # ----- Gender analysis -----
    if 'Q2' in df.columns:
        df['gender_normalized'] = df['Q2'].apply(normalize_gender)  # Normalize gender values
        top_gender = df['gender_normalized'].value_counts().idxmax()  # Most common gender
        insights.append(f"Most common gender: {top_gender}")
        gender_dist = df['gender_normalized'].value_counts(normalize=True) * 100  # Percentage distribution
        gender_dist = {k: round(v, 2) for k, v in gender_dist.items()}  # Round percentages
        insights.append(f"Gender distribution: {gender_dist}")

    # ----- Jobs -----
    top_jobs = most_common_jobs(df)
    if top_jobs:
        insights.append(f"Top job roles: {top_jobs}")

    # ----- Programming Languages -----
    top_lang = most_popular_language(df)
    insights.append(f"Top programming languages: {top_lang}")

    # ----- Salary -----
    avg = avg_salary(df)
    if avg:
        insights.append(f"Average salary: ${avg:,.0f}")

    # ----- Dashboard (Charts) -----
    dashboard_file = None
    if plot:
        fig, axs = plt.subplots(3, 1, figsize=(8, 12))  # 3 rows, 1 column of charts

        # Gender chart
        if 'Q2' in df.columns:
            pd.Series(gender_dist).plot(kind='bar', color='skyblue', ax=axs[0], title="Gender Distribution")
            axs[0].set_ylabel("Percentage")

        # Job chart
        if top_jobs:
            pd.Series(top_jobs).plot(kind='bar', color='orange', ax=axs[1], title="Top Job Roles")
            axs[1].set_ylabel("Count")

        # Salary chart
        q10_cols = [col for col in df.columns if "Q10" in col]
        salaries = pd.Series(dtype=float)

        # Reuse salary conversion helper function
        def salary_to_number(x):
            if pd.isna(x):
                return np.nan
            match = re.findall(r"\d+", str(x).replace(",", ""))
            if len(match) == 2:
                return (int(match[0]) + int(match[1])) / 2
            elif len(match) == 1:
                return int(match[0])
            return np.nan

        for col in q10_cols:
            salaries = pd.concat([salaries, df[col].apply(salary_to_number)])

        # If salary data exists, plot histogram
        if not salaries.dropna().empty:
            salaries.plot(kind='hist', bins=20, color='red', ax=axs[2], title="Salary Distribution")
            axs[2].set_xlabel("Salary ($)")
        else:
            # If no salary data is found, show a placeholder text instead of empty chart
            axs[2].text(0.5, 0.5, 'No salary data available', ha='center', va='center', fontsize=12)
            axs[2].set_title("Salary Distribution")
            axs[2].set_xticks([])
            axs[2].set_yticks([])

        plt.tight_layout()  # Adjust layout so charts don't overlap
        dashboard_file = "summary_dashboard.png"  # Save the file
        plt.savefig(dashboard_file)
        plt.close()

    return insights, dashboard_file  # Return insights and dashboard filename
