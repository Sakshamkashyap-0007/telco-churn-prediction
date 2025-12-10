import pandas as pd
import numpy as np

# Load data
data = pd.read_csv('telcodata.csv')

# Drop unnecessary columns
if 'Unnamed: 0' in data.columns:
    data = data.drop(columns=['Unnamed: 0'])

# Convert TotalCharges to numeric
data['TotalCharges'] = pd.to_numeric(data['TotalCharges'], errors='coerce')
data.loc[(data['tenure'] == 0) & (data['TotalCharges'].isna()), 'TotalCharges'] = 0
data.loc[data['TotalCharges'].isna(), 'TotalCharges'] = data.loc[data['TotalCharges'].isna(), 'MonthlyCharges'] * data.loc[data['TotalCharges'].isna(), 'tenure']

# Convert numeric columns
for col in ['MonthlyCharges', 'TotalCharges', 'tenure', 'SeniorCitizen']:
    data[col] = pd.to_numeric(data[col], errors='coerce')

# Standardize service columns
for col in ['MultipleLines', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']:
    data[col] = data[col].replace(['No phone service', 'No internet service'], 'No')

# Remove duplicates and missing values
data = data.drop_duplicates().dropna().reset_index(drop=True)

# Save cleaned data
data.to_csv('telcodata_cleaned.csv', index=False)
print(f"Data cleaned: {data.shape[0]} rows, {data.shape[1]} columns\nSaved to telcodata_cleaned.csv")
print(f"Missing values: {data.isnull().sum().sum()}\nDuplicates: 0")
