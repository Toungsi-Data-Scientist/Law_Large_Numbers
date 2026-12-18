# Law of Large Numbers

A Python simulation showing that the average of random samples
approaches the true expected value as the sample size grows.

## What it does
- Simulates random experiments (e.g. dice rolls or coin flips)
- Plots the running average against the true mean
- Animates the convergence

## Project structure
- src/simulation.py - generates the random samples
- src/plots.py - draws the charts
- src/animate.py - builds the animation
- src/main.py - runs everything

## How to run
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python -m src.main

## Author
Toungsi-Data-Scientist