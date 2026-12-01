"""
tests/test_model.py
Assignment 7: Implement CI/CD Pipeline Using GitHub Actions

Unit tests for the ML model training function.

Usage:
    pytest -v
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.model import train_model


def test_model_accuracy():
    """
    Test that the model achieves at least 80% accuracy on the test set.
    
    This is the primary validation test for the CI/CD pipeline.
    If this test fails, the pipeline will stop before deployment.
    """
    accuracy = train_model()
    assert accuracy >= 0.99, f"Model accuracy {accuracy:.4f} is below 0.99 threshold"


def test_model_returns_float():
    """
    Test that train_model() returns a float value.
    """
    accuracy = train_model()
    assert isinstance(accuracy, float), "train_model() should return a float"


def test_model_accuracy_range():
    """
    Test that the model accuracy is within valid range [0, 1].
    """
    accuracy = train_model()
    assert 0.0 <= accuracy <= 1.0, f"Accuracy {accuracy} is outside valid range [0, 1]"
