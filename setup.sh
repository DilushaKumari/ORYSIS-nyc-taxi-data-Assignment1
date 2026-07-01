#!/bin/bash

set -e

echo "========================================"
echo "ORYSYS Data Engineering Assignment Setup"
echo "========================================"

echo ""
echo "Step 1: Creating project folders..."

mkdir -p data
mkdir -p logs
mkdir -p scripts
mkdir -p sql

echo "✔ Project folders created."

echo ""
echo "Step 2: Creating Python virtual environment..."

python -m venv venv

echo "✔ Virtual environment created."

echo ""
echo "Step 3: Installing Python dependencies..."

venv/Scripts/python -m pip install --upgrade pip
venv/Scripts/python -m pip install -r requirements.txt

echo "✔ Python dependencies installed."

#-----------------------------------------
# Download NYC Taxi Dataset
#-----------------------------------------
echo ""
echo "Step 4: Downloading NYC Yellow Taxi datasets..."

BASE_URL="https://d37ci6vzurychx.cloudfront.net/trip-data"

curl -L -o data/yellow_tripdata_2023-01.parquet \
"$BASE_URL/yellow_tripdata_2023-01.parquet"

curl -L -o data/yellow_tripdata_2023-02.parquet \
"$BASE_URL/yellow_tripdata_2023-02.parquet"

echo "✔ Datasets downloaded."

echo ""
echo "========================================"
echo "Setup Completed Successfully!"
echo "========================================"