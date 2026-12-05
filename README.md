# 🛒 BasketIQ

An intelligent shopping basket and product recommendation system powered by frequent itemset mining and association rule analysis.

## Overview

BasketIQ analyses historical retail transactions to discover purchasing patterns and dynamically recommend products based on the customer's shopping basket.

Developed as an academic project for the **Mining of Massive Datasets (MMD)** course.

## Features

- Interactive shopping interface
- Searchable product catalogue
- Dynamic basket-based recommendations
- Association rule mining
- Support, confidence and lift analysis
- Comparative algorithm benchmarking
- Runtime, memory and scalability analysis
- Held-out recommendation evaluation

## Algorithms

- Apriori
- PCY (Park-Chen-Yu)
- FP-Growth
- Association Rule Mining

## Tech Stack

Python, Pandas, NumPy, MLxtend, Matplotlib, Jupyter Notebook, HTML, CSS and JavaScript.

## Dataset

The project uses the UCI Online Retail Dataset, containing 541,909 historical retail transaction records.

[Download Dataset](https://archive.ics.uci.edu/dataset/352/online-retail)

## Getting Started

1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Download and place `Online Retail.xlsx` in the project directory.
4. Execute `BasketIQ.ipynb`.
5. Run `%run -i export_basket_data.py` inside the notebook.
6. Open `BasketIQ.html` in your browser.
7. Import the generated `basket_data.json` file.

## Objective

To investigate the effectiveness and scalability of frequent itemset mining algorithms and demonstrate their practical application in e-commerce recommendation systems.

## Project Status

Under active development.