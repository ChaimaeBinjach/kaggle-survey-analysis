# main.py
import pandas as pd
from data_cleaning import clean_data      # Import the function to clean the dataset
from insights import generate_insights    # Import the function to generate insights and plots

# 1️⃣ Load the survey dataset
file_path = "kaggle_survey_2017_2021.csv"   # Path to the CSV file
df = pd.read_csv(file_path, low_memory=False) # Read CSV into a pandas DataFrame

# Print basic info about the raw dataset
print("✅ Raw data info:")
print(df.info())                              # Shows number of rows, columns, and data types
print("\nColumns in dataset:", len(df.columns))  # Print total number of columns

# 2️⃣ Clean the dataset
df_clean = clean_data(df)                     # Apply cleaning: remove duplicates, handle missing values, normalize gender, etc.
print("\n✅ Cleaned data info:")
print(df_clean.info())                         # Show info about the cleaned dataset

# 3️⃣ Generate insights and plots
insights, dashboard_file = generate_insights(df_clean, plot=True)  # Generate top insights and create a summary dashboard if plot=True

# 4️⃣ Display the top insights in a readable format
print("\n🌟 Top Insights from Kaggle Survey:")
for i, insight in enumerate(insights, 1):    # Enumerate through insights for numbering
    print(f"{i}. {insight}")

# Print where the dashboard image was saved
print(f"\n📊 Dashboard saved as '{dashboard_file}'")
