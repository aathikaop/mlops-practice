# Iris MLOps Practice

## Project

This project trains a Logistic Regression model on the Iris dataset.

## Project Structure

```
data/
models/
src/
reports/
notebooks/
```

## Create Virtual Environment

```bash
py -m venv .venv
```

## Activate

```bash
.\.venv\Scripts\Activate.ps1
```

## Install Packages

```bash
pip install -r requirements.txt
```

## Run

Generate dataset

```bash
py src\save_dataset.py
```

Train

```bash
py src\train.py
```

Predict

```bash
py src\predict.py
```