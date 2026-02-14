# Pandas Data Analysis - Visa Number in Japan

import pandas as pd
import numpy as np
from datetime import datetime

# -------------------------------------
# Load Dataset


df = pd.read_csv("visa_number_in_japan.csv")

print("Original Data:")
print(df.head())

# Basic Information

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Example Calculation (If year column exists)


# Suppose dataset has 'Year' and 'Number_of_Visas'


if "Year" in df.columns:
    print("\nAvailable Years:")
    print(df["Year"].unique())


# Numerical Analysis

numeric_columns = df.select_dtypes(include=[np.number]).columns

for col in numeric_columns:
    print(f"\nAnalysis for {col}:")
    print("Mean:", np.mean(df[col]))
    print("Median:", np.median(df[col]))
    print("Max:", np.max(df[col]))
    print("Min:", np.min(df[col]))
    print("Standard Deviation:", np.std(df[col]))

# Normalisation (for first numeric column)

if len(numeric_columns) > 0:
    col = numeric_columns[0]
    df["normalized_" + col] = (
        (df[col] - np.mean(df[col])) /
        np.std(df[col])
    )

    print("\nData After Normalization:")
    print(df.head())

print("\nProgram Executed Successfully")
