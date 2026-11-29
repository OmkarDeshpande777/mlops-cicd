# MLOps CI/CD Pipeline with GitHub Actions

## Assignment 7: Implement CI/CD Pipeline Using GitHub Actions

This project demonstrates a complete CI/CD pipeline for a machine learning application using GitHub Actions.

## Project Structure

```
mlops-cicd/
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # GitHub Actions workflow
├── src/
│   └── model.py              # ML model training
├── tests/
│   └── test_model.py         # Unit tests
├── requirements.txt          # Python dependencies
├── app.py                    # Application entry point
└── README.md                 # This file
```

## Overview

This CI/CD pipeline automates the following workflow:

```
Code Commit → Build → Test → Deploy
```

The pipeline is triggered on:
- Push to the `main` branch
- Pull Request to the `main` branch

## Pipeline Stages

### 1. Continuous Integration (CI)
The CI stage performs the following steps:
- ✓ Check out the latest source code
- ✓ Set up Python environment (3.11)
- ✓ Install dependencies from requirements.txt
- ✓ Execute unit tests with pytest

**If tests fail:** The pipeline stops and deployment is skipped.

### 2. Continuous Deployment (CD)
The CD stage executes only if:
- All tests pass
- The commit is on the `main` branch

Deployment steps:
- ✓ Check out the source code
- ✓ Simulate deployment (can be replaced with actual cloud deployment)

## Setup Instructions

### Prerequisites
- GitHub account
- Git installed locally
- Python 3.11+ (recommended)

### Step 1: Clone the Repository
```bash
git clone https://github.com/<your-username>/mlops-cicd.git
cd mlops-cicd
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Tests Locally
```bash
pytest -v
```

### Step 4: Run the Application
```bash
python app.py
```

## Project Files

### src/model.py
Trains a Logistic Regression model on the Iris dataset with the following features:
- Loads the Iris dataset from scikit-learn
- Splits data into 80% training, 20% testing
- Trains Logistic Regression with max_iter=200
- Returns accuracy score on the test set

### tests/test_model.py
Contains unit tests for the model:
- `test_model_accuracy()`: Verifies accuracy >= 0.80
- `test_model_returns_float()`: Validates return type
- `test_model_accuracy_range()`: Checks accuracy is in [0, 1]

### .github/workflows/ci-cd.yml
GitHub Actions workflow configuration with two jobs:
1. **test**: Runs on ubuntu-latest, installs dependencies, executes tests
2. **deploy**: Runs only after test success on main branch, simulates deployment

## CI/CD Pipeline in Action

### Successful Pipeline
When all tests pass:
```
✓ Test ML Application
  ✓ Checkout Repository
  ✓ Setup Python
  ✓ Install Dependencies
  ✓ Run Unit Tests
✓ Deploy Application
  ✓ Checkout Repository
  ✓ Deployment Simulation
```

### Failed Pipeline (Test Failure)
When tests fail (e.g., accuracy threshold set too high):
```
✗ Test ML Application
  ✓ Checkout Repository
  ✓ Setup Python
  ✓ Install Dependencies
  ✗ Run Unit Tests
✓ Deploy Application (SKIPPED - tests failed)
```

## Testing Failure Scenario

To demonstrate the CI/CD principle that deployment only happens after successful validation:

1. Modify `tests/test_model.py`:
   ```python
   assert accuracy >= 0.99  # Unreasonably high threshold
   ```

2. Commit and push:
   ```bash
   git add tests/test_model.py
   git commit -m "Test failure scenario"
   git push origin main
   ```

3. Observe in GitHub Actions:
   - Tests will fail
   - Deployment will be skipped

4. Restore the original threshold:
   ```python
   assert accuracy >= 0.80
   ```

5. Commit and push again:
   ```bash
   git add tests/test_model.py
   git commit -m "Restore accuracy threshold"
   git push origin main
   ```

## Extending the Pipeline

### Adding More Tests
Add additional test functions in `tests/test_model.py`:
```python
def test_something():
    assert some_condition == expected_value
```

### Adding Linting
Add a linting step to the workflow:
```yaml
- name: Lint Code
  run: |
    pip install flake8
    flake8 src/ tests/
```

### Real Deployment
Replace the deployment simulation with actual deployment:
```yaml
- name: Deploy to Cloud
  run: |
    # Example: Deploy to AWS, Azure, GCP, etc.
    # Replace with your actual deployment commands
    echo "Deploying to production..."
```

## Benefits of CI/CD in MLOps

1. **Automated Validation**: Code is automatically tested on every commit
2. **Early Bug Detection**: Issues are caught before reaching production
3. **Consistent Environment**: All developers use the same test environment
4. **Rapid Feedback**: Developers get immediate feedback on their changes
5. **Safe Deployment**: Deployment only occurs after successful validation
6. **Reproducibility**: The entire pipeline is defined in code

## Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [scikit-learn Documentation](https://scikit-learn.org/stable/documentation.html)
- [pytest Documentation](https://docs.pytest.org/)

## License

This project is created for educational purposes as part of the MLOps curriculum.
