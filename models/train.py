import os
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import MultinomialNB
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
import json

# Setup paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'disease_dataset.csv')
MODEL_DIR = os.path.join(BASE_DIR, 'models')
os.makedirs(MODEL_DIR, exist_ok=True)

def train_and_evaluate():
    print("Loading dataset...")
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}. Run generate_dataset.py first.")
        
    df = pd.read_csv(DATA_PATH)
    
    # Split features and target
    X = df.drop('Disease', axis=1)
    y = df['Disease']
    
    # Save feature names
    features = list(X.columns)
    
    # Encode target labels
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # Split train/test
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded)
    
    print(f"Training features: {X_train.shape[1]}")
    print(f"Training samples: {X_train.shape[0]}")
    print(f"Testing samples: {X_test.shape[0]}")
    
    # Define models to compare
    models = {
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Naive Bayes": MultinomialNB(),
        "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric='mlogloss', random_state=42)
    }
    
    results = {}
    best_acc = 0.0
    best_model_name = None
    best_model = None
    
    print("\nTraining and evaluating models...")
    for name, model in models.items():
        try:
            print(f"Training {name}...")
            model.fit(X_train, y_train)
            
            # Predict
            y_pred = model.predict(X_test)
            
            # Metrics
            acc = accuracy_score(y_test, y_pred)
            precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='weighted', zero_division=0)
            
            results[name] = {
                "Accuracy": float(acc),
                "Precision": float(precision),
                "Recall": float(recall),
                "F1-Score": float(f1)
            }
            print(f"{name} - Accuracy: {acc:.4f}, F1-Score: {f1:.4f}")
            
            # Update best model
            if acc > best_acc:
                best_acc = acc
                best_model_name = name
                best_model = model
        except Exception as e:
            print(f"Error training {name}: {e}")
            
    # Save performance metrics comparison
    comparison_file = os.path.join(MODEL_DIR, "model_comparison.json")
    with open(comparison_file, "w") as f:
        json.dump(results, f, indent=4)
    print(f"\nModel comparison saved to {comparison_file}")
    
    if best_model is not None:
        print(f"\nBest Model: {best_model_name} (Accuracy: {best_acc:.4f})")
        # Save best model
        model_file = os.path.join(MODEL_DIR, "best_model.joblib")
        joblib.dump(best_model, model_file)
        
        # Save encoders & features
        metadata = {
            "features": features,
            "label_encoder": le,
            "best_model_name": best_model_name,
            "accuracy": best_acc
        }
        metadata_file = os.path.join(MODEL_DIR, "model_metadata.joblib")
        joblib.dump(metadata, metadata_file)
        print(f"Best model saved to {model_file}")
        print(f"Model metadata saved to {metadata_file}")
    else:
        print("Error: No models trained successfully.")

if __name__ == "__main__":
    train_and_evaluate()
