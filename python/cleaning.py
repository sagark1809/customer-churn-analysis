import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/telco_customer_churn.csv")


# BASIC INSPECTION
print(df.head())
print(df.info())
print(df.isnull().sum())



# DATA CLEANING
# 1) Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

# 2) Drop missing values
df = df.dropna()

# 3) Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 4) Convert churn to binary
df["churn"] = df["churn"].map({"Yes": 1, "No": 0})

# 5) Convert Yes/No columns to 1/0
binary_cols = ["partner", "dependents", "phone_service", "paperless_billing"]

for col in binary_cols:
    if col in df.columns:
        df[col] = df[col].map({"Yes": 1, "No": 0})


# SAVE CLEAN DATA
df.to_csv("data/processed/cleaned_churn_data.csv", index=False)

print("✅ Data cleaned and saved successfully!")