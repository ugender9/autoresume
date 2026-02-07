import firebase_admin
from firebase_admin import credentials, firestore
import os

# Check if service account key exists
key_path = "backend/serviceAccountKey.json"
if os.path.exists(key_path):
    cred = credentials.Certificate(key_path)
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    print("Firebase initialized successfully.")
else:
    print("Warning: serviceAccountKey.json not found. Firebase features disabled.")
    db = None
