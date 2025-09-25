# 🚲 Bike Rental Demand Prediction  

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/scikit--learn-ML-yellow?style=for-the-badge&logo=scikit-learn" />
  <img src="https://img.shields.io/badge/XGBoost-Boosting-orange?style=for-the-badge&logo=xgboost" />
  <img src="https://img.shields.io/badge/License-MIT-red?style=for-the-badge" />
</p>

<p align="center">
  A machine learning project for <b>predicting bike rental demand</b> using regression models.  
  The project compares different algorithms and evaluates performance with multiple metrics.  
</p>

---

## 🧠 About
This project predicts **bike rental demand** based on various features from the `BikeData.csv` dataset.  
It explores and compares multiple machine learning regression algorithms to identify the best-performing model.  
The results can guide decision-making for bike-sharing platforms and urban planning.  

---

## ✨ Features
- 📊 Uses multiple regression models for comparison.  
- ⚡ Implements **Linear Regression, Decision Tree, Random Forest, XGBoost, and Gradient Boosting**.  
- 📈 Evaluates models using **MSE, RMSE, MAE, R², and Adjusted R²**.  
- 📑 Includes Jupyter Notebook (`bike_rental.ipynb`) with data preprocessing, EDA, and model training.  
- 🖥️ Contains a ready-to-run app (`bike_rental_prediction_app`).  

---

## 📊 Dataset
- File: `BikeData.csv`  
- Contains bike rental demand and associated features (e.g., weather, season, working day, etc.).  
- Preprocessing included feature scaling, handling categorical variables, and splitting into train/test sets.  

---

## ⚙️ Installation

```bash
# Clone repo
git clone https://github.com/Danakin01/bike_rental_demand_prediction.git
cd bike_rental_demand_prediction

# (Optional) Create virtual environment
python -m venv venv
.\venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

🚀 Usage
Run Notebook
```bash

jupyter notebook bike_rental.ipynb
Run App
bash
Copy code
python bike_rental_prediction_app.py
```

🗂️ Project Structure
```bash

bike_rental_demand_prediction/
│── bike_rental_prediction_app   # App script
│── src/                         # Source code for model building
│── BikeData.csv                 # Dataset
│── bike_rental.ipynb            # Model training & evaluation notebook
│── requirements.txt             # Dependencies
└── README.md
```
## 📈 Model Performance  

| Model                     | MSE       | RMSE   | MAE   | Train R² | Test R² | Adjusted R² |
|----------------------------|-----------|--------|-------|----------|---------|-------------|
| Linear Regression          | 137318.33 | 370.56 | 254.36 | 0.5841   | 0.5921  | 0.5893      |
| Decision Tree Regressor    | 89652.43  | 299.42 | 184.75 | 0.7640   | 0.7337  | 0.7311      |
| Random Forest Regressor    | 80987.08  | 284.58 | 174.02 | 0.7827   | 0.7595  | 0.7571      |
| XGBoost Regressor          | 49913.44  | 223.41 | 121.23 | 0.9475   | 0.8518  | 0.8503      |
| Gradient Boosting Regressor| 52502.06  | 229.13 | 124.22 | 0.9297   | 0.8441  | 0.8425      |

🏆 **Best Model:** **XGBoost Regressor** → `Test R²: 0.85`


🛠️ Dependencies
Package	Purpose
pandas	Data analysis
numpy	Numerical operations
matplotlib	Data visualization
seaborn	Statistical plotting
scikit-learn	ML models & evaluation
xgboost	Gradient boosting algorithm

📝 Notes
XGBoost outperformed other models, achieving the highest R² score (0.85).

Random Forest and Gradient Boosting also performed well.

Linear Regression showed the weakest performance compared to tree-based methods.

Further improvements possible with hyperparameter tuning and feature engineering.

📜 License
This project is licensed under the MIT License.

🤝 Contributing
Fork the repo

Create a feature branch (git checkout -b feature/YourFeature)

Commit changes (git commit -m "Add feature")

Push (git push origin feature/YourFeature)

Open a Pull Request

📧 Contact
💡 Issues & PRs welcome!

📩 Email: danielakinwande00@gmail.com
🌐 GitHub: Danakin01
🔗 LinkedIn: Daniel Akinwande

<p align="center">Built with ❤️ by <b>DANAKIN</b></p>
