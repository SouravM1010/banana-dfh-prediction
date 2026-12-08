# Banana Genomic Prediction – DFH

## Project Overview

This project explores the use of banana genomic data and machine learning to predict a DFH-related trait using SNP markers.

The work involved genomic data processing, genome-wide association analysis, feature selection, machine learning model training, and evaluation.

## Project Workflow

- Genomic and phenotype data preparation
- Quality control and sample matching
- SNP marker processing and selection
- Genome-wide association analysis (GWAS)
- Machine learning model development
- Model validation and prediction
- Candidate SNP and gene annotation
- Development of a local web interface to demonstrate predictions and results

## Models and Tools

**Machine Learning:** Random Forest, XGBoost, Ridge Regression and other regression models explored during evaluation

**Tools:** Python, Pandas, NumPy, Scikit-learn, XGBoost, FastAPI, React, Vite

## Results

The project included GWAS analysis, SNP ranking, candidate gene annotation, and machine learning evaluation.

The Manhattan plot and selected validation results are included in the `results/` directory.

Model performance was limited, indicating that predicting the trait from the available genomic markers remains challenging.

## Web Interface

A local web application was developed to demonstrate sample predictions and display associated SNP/gene information.

Screenshots of the interface are available in `docs/images/`.

The application was developed for local demonstration. The genomic dataset and trained model files are not included in this repository.

## Repository Contents

- `Backend/` – API code for prediction and result retrieval
- `frontend/` – React-based user interface
- `scripts/` – Data processing, GWAS, model training and analysis scripts
- `results/` – Selected plots and result files
- `docs/images/` – Screenshots of the web interface

## Data and Reproducibility

Large genomic datasets, intermediate genotype files, and trained model files are excluded from this repository due to their size and data-management considerations.

As a result, the application cannot be run directly from this repository without obtaining the required data and model files and configuring the local environment.

## Project Status

This repository documents the project workflow, code, selected results, and local application developed during the study.
