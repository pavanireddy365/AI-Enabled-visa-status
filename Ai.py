# Pandas Data Analysis

import pandas as pd
import numpy as np
from datetime import datetime

# Creating sample visa data

data = {
    "application_date": ["2024-01-05", "2024-02-12", "2024-03-18"],
    "decision_date": ["2024-02-10", "2024-03-25", "2024-04-30"],
    "country": ["India", "Canada", "UK"],
    "visa_type": ["Work", "Student", "Tourist"]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Convert dates to datetime format

df["application_date"] = pd.to_datetime(df["application_date"])
df["decision_date"] = pd.to_datetime(df["decision_date"])

# Calculate processing time

df["processing_days"] = (
    df["decision_date"] - df["application_date"]
).dt.days

print("\nAfter Calculating Processing Days:")
print(df)


# Average processing time

print("\nAverage Processing Time:", df["processing_days"].mean())
# Filter rows (greater than 30 days)

print("\nProcessing Days greater than 30:")
print(df["processing_days"] > 30)

# Create delay column

df["delay_status"] = df["processing_days"].apply(
    lambda x: "High Delay" if x > 35 else "Low Delay"
)

print("\nFinal Data with Delay Status:")
print(df)

# Numpy Calculations

processing_array = np.array(df["processing_days"])

print("\nMean:", np.mean(processing_array))
print("Median:", np.median(processing_array))
print("Max:", np.max(processing_array))
print("Min:", np.min(processing_array))
print("Standard Deviation:", np.std(processing_array))

# Normalisation

df["normalized_processing"] = (
    (df["processing_days"] - np.mean(df["processing_days"])) /
    np.std(df["processing_days"])
)

print("\nData After Normalization:")
print(df)

