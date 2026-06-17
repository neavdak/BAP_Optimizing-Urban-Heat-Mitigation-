import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib
import os

def load_and_preprocess_data(input_path="data/raw/mock_city_data.csv", output_dir="data/processed/"):
    print(f"Loading data from {input_path}...")
    df = pd.read_csv(input_path)
    
    # Added Water_Proximity
    features = ['NDVI', 'NDBI', 'Albedo', 'Water_Proximity']
    target = 'LST'
    
    X = df[features]
    y = df[target]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    os.makedirs(output_dir, exist_ok=True)
    scaler_path = os.path.join(output_dir, 'scaler.joblib')
    joblib.dump(scaler, scaler_path)
    
    train_df = pd.DataFrame(X_train_scaled, columns=features)
    train_df[target] = y_train.values
    test_df = pd.DataFrame(X_test_scaled, columns=features)
    test_df[target] = y_test.values
    
    train_df.to_csv(os.path.join(output_dir, 'train.csv'), index=False)
    test_df.to_csv(os.path.join(output_dir, 'test.csv'), index=False)
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler

if __name__ == "__main__":
    load_and_preprocess_data()
