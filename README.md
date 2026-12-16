# PriorityTSP — Delivery Route Optimization

A Python implementation of the Traveling Salesman Problem (TSP)
with priority-based delivery optimization.

## Implemented Algorithms

- Brute Force
- Nearest Neighbor
- 2-opt Local Search
- Simulated Annealing

## Features

- Delivery route optimization.
- Priority customer handling.
- Configurable objective function.
- Random problem generation.
- Route visualization.
- Algorithm performance comparison.
- Parameter tuning and scalability experiments.
- Automatic portfolio visualization.

## Experimental Results

Comparison between Nearest Neighbor and 2-opt
on 50 generated customers with seed 42.

| Metric | Improvement |
|---|---:|
| Route length | 11.85% |
| Priority waiting metric | 12.97% |
| Objective function | 12.20% |

These results are based on a simulated delivery scenario.

## Visualization

![Route optimization results](portfolio.png)

## Technologies

- Python 3.11
- NumPy
- Matplotlib
- Microsoft Visual Studio
- Git

## Installation

    pip install -r requirements.txt

## Run

    python PriorityTSP.py

## About

Academic project developed at the Institute for
Applied System Analysis, Igor Sikorsky Kyiv Polytechnic
Institute, as part of the Optimization Methods course.