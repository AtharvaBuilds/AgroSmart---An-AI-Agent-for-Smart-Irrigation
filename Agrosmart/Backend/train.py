import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import argparse

def train_model(csv_path, output_path):
    """Trains a model using the final correct column names and saves it."""
    print(f"Loading data from {csv_path}...")
    df = pd.read_csv(csv_path)

    # --- FINAL CORRECTED COLUMN NAMES ---
    # These names now EXACTLY match your CSV file.
    feature_cols = [
        'Soil Moisture', 
        'Temperature', 
        ' Soil Humidity',  # Corrected: with a leading space
        'rainfall'
    ]
    target_col = 'Status'  # Corrected: from 'Result' to 'Status'

    print(f"Using features: {feature_cols}")
    print(f"Using target: {target_col}")

    # Drop rows with any missing values in our selected columns
    df.dropna(subset=feature_cols + [target_col], inplace=True)
    
    # The 'Status' column is text ('ON'/'OFF'). We must convert it to numbers (1/0) for the model.
    df[target_col] = df[target_col].apply(lambda x: 1 if str(x).strip().upper() == 'ON' else 0)
    
    # Select only the columns we need for training
    X = df[feature_cols]
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training RandomForestClassifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model accuracy on test set: {acc:.4f}")
    
    print(f"Saving model and features to {output_path}...")
    bundle = {"model": model, "feature_cols": feature_cols}
    joblib.dump(bundle, output_path)
    print("Model saved successfully!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train a prediction model.")
    parser.add_argument("--csv", type=str, required=True, help="Path to the training CSV file.")
    parser.add_argument("--out", type=str, required=True, help="Path to save the output model file.")
    args = parser.parse_args()
    train_model(args.csv, args.out)

