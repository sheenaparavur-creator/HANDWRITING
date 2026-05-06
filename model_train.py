import joblib
import numpy as np
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import os

def train():
    """
    Loads MNIST dataset, trains a RandomForest model, and saves it.
    """
    print("Loading MNIST dataset... (This might take a while the first time)")
    # Load dataset
    mnist = datasets.fetch_openml('mnist_784', version=1, as_frame=False)
    X, y = mnist.data, mnist.target

    # Normalize pixel values
    X = X / 255.0

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print(f"Training on {len(X_train)} samples...")
    # Initialize and train model
    # Using small parameters for faster training in demo environment
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)

    # Evaluate
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    print(f"Model trained. Accuracy: {acc:.4f}")

    # Save model
    joblib.dump(model, 'model.pkl')
    print("Model saved as model.pkl")
    return acc

if __name__ == "__main__":
    train()
