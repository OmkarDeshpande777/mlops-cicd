"""
src/model.py
Assignment 7: Implement CI/CD Pipeline Using GitHub Actions

This module trains a Logistic Regression model on the Iris dataset.

Usage:
    python -m src.model

Returns:
    Model accuracy on the test set
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import numpy as np


def train_model():
    """
    Train a Logistic Regression model on the Iris dataset.

    Returns:
        float: Accuracy score on the test set
    """
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data,
        iris.target,
        test_size=0.2,
        random_state=42
    )
    y_train_misaligned = np.roll(y_train, 1)  # BUG: labels shifted by one
    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train_misaligned)
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    return accuracy


if __name__ == "__main__":
    accuracy = train_model()
    print(f"Model Accuracy: {accuracy:.4f}")
