# Training Report-2026 — Online Shopping Intention Analysis

An end-to-end Machine Learning & Flask Analytics Dashboard that predicts whether an online store visitor will complete a purchase (`Revenue = True/False`) using clickstream behavioral signals.

## Tech Stack
- **Language:** Python 3.12
- **Data & EDA:** Pandas, NumPy, Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn (Logistic Regression, Decision Tree, Random Forest)
- **Web Dashboard:** Flask, HTML5, CSS3, Jinja2

## Project Structure

```text
OnlineShopping/
│
├── app.py                     # Flask web server, dashboard routes & JSON API
├── model.py                   # ML pipeline training, evaluation & Seaborn/Matplotlib charts
├── dataset/
│     online_shoppers_intention.csv
│
├── templates/
│     index.html               # Interactive analytics dashboard & live predictor
│     result.html              # Multi-model prediction report & behavioral diagnostics
│
├── static/
│     style.css                # Dashboard styling
│     image.jpg                # Hero banner artwork
│     charts/                  # Generated Matplotlib/Seaborn figures
│
└── requirements.txt           # Python dependencies
```

## Model Benchmark (20% Stratified Test Split, N = 2,466)

| Classifier | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Logistic Regression | 88.08% | 73.66% | 35.86% | 48.24% | 0.8830 |
| Decision Tree | 88.56% | 67.99% | 49.48% | 57.27% | 0.8828 |
| **Random Forest (Best)** | **89.86%** | **78.45%** | **47.64%** | **59.28%** | **0.9189** |

## Quickstart

```bash
cd OnlineShopping
pip install -r requirements.txt
python model.py
python app.py
```

Open `http://127.0.0.1:5000` in your browser to explore the dashboard and run live predictions.
