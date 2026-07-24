# Iris Machine learning Project

## Project Overview

This project demonstrates a simple machine learning workflow using the Iris dataset while practicing MLOps fundamentals such as:

- Virtual environments
- Git and GitHub
- Project structure
- Model training
- Model prediction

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