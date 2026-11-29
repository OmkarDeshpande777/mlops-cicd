"""
app.py
Assignment 7: Implement CI/CD Pipeline Using GitHub Actions

Main application entry point for the ML project.

This can be extended to serve predictions or provide an API interface.

Usage:
    python app.py
"""

from src.model import train_model


def main():
    """
    Main application function.
    
    Trains the model and prints the accuracy.
    """
    print("="*70)
    print("ML Model Training Application")
    print("="*70)
    print("\nTraining Logistic Regression model on Iris dataset...")
    
    accuracy = train_model()
    
    print(f"\nModel Accuracy: {accuracy:.4f}")
    print("\nTraining complete!")
    
    if accuracy >= 0.80:
        print("[PASS] Model meets accuracy threshold (>= 0.80)")
    else:
        print("[FAIL] Model does not meet accuracy threshold")
    
    print("="*70)


if __name__ == "__main__":
    main()
