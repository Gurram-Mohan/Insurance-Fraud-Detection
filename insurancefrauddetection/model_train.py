# model_train.py

import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Load dataset (Original dataset for training)
df = pd.read_csv("insurance.csv")

# Select features used in app.py
X = df[[
    "age",
    "months_as_customer",
    "policy_annual_premium",
    "total_claim_amount"
]]

# Target column (must exist in dataset)
y = df["fraud_reported"]   # change if your column name is different

# Convert target if Yes/No
if y.dtype == "object":
    y = y.map({"Y": 1, "N": 0})

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("fraud_model.pkl", "wb"))

print("✅ Model trained and saved as fraud_model.pkl")