import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd

# Initialize Firebase
cred = credentials.Certificate("../service_accounts.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

# Load dataset
df = pd.read_csv("../data/diabetes.csv")

# Upload rows to Firestore
for i, row in df.iterrows():
    db.collection("datasets").document(str(i)).set(row.to_dict())

print("Dataset uploaded successfully!")