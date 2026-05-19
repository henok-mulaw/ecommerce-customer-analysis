import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Dataset path
file_path = project_folder / "data" / "ecommerce_data.csv"

# Read dataset
df = pd.read_csv(file_path)

# First rows
print("\nFIRST 5 ROWS:")
print(df.head())

# Dataset info
print("\nDATASET INFO:")
print(df.info())

# Column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Total annual income
print("\nTOTAL ANNUAL INCOME:")
print(df["annual_income_k$"].sum())

# Average annual income
print("\nAVERAGE ANNUAL INCOME:")
print(df["annual_income_k$"].mean())

# Gender count
print("\nGENDER COUNT:")
print(df["gender"].value_counts())

# Spending score statistics
print("\nSPENDING SCORE STATS:")
print(df["spending_score"].describe())

# Age statistics
print("\nAGE STATISTICS:")
print(df["age"].describe())