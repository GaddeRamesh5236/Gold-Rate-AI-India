# 🪙 Gold Rate AI – India

### Real-Time Gold Rate Analysis | Machine Learning | Generative AI

An end-to-end Data Science project that analyzes international gold market data, calculates indicative Indian gold prices, performs historical data analysis, predicts gold prices using Machine Learning, and provides an AI-powered assistant using Google Gemini.

<p align="center">
  <a href="https://gold-rate-ai-india.streamlit.app/"><strong>🚀 Live Application</strong></a> |
  <a href="https://github.com/GaddeRamesh5236/Gold-Rate-AI-India"><strong>💻 GitHub Repository</strong></a>
</p>

---

## 📌 Project Overview

Gold Rate AI – India is an interactive Streamlit dashboard designed to monitor, analyze, and estimate gold prices in India.

The application collects international gold futures and USD/INR exchange-rate data using Yahoo Finance. It converts the market data into indicative 24K, 22K, and 18K gold values per gram.

It also uses Machine Learning algorithms for experimental price forecasting and Google Gemini for intelligent gold-related question answering.

## ✨ Key Features

### 1. 🏠 Home Dashboard
- Current indicative gold prices.
- 24K, 22K and 18K gold values.
- USD/INR exchange rate.
- Historical gold price trends.
- Percentage change analysis.

### 2. 🪙 Live Gold Rates
- Indicative gold prices per gram.
- Gold prices per 10 grams.
- Multiple gold purity calculations.
- Market data visualization.
- CSV data download.

### 3. 📊 Historical Price Analysis
- Daily, weekly and monthly analysis.
- Historical gold price trends.
- Exploratory Data Analysis (EDA).
- Statistical summaries.
- Interactive charts.

### 4. 🤖 Machine Learning Prediction
- Gold price forecasting.
- Multiple regression algorithms.
- Model performance comparison.
- MAE, RMSE and R² evaluation.
- Adjustable prediction periods.

### 5. 🧠 AI Gold Assistant
- Google Gemini API integration.
- Gold purity explanations.
- Gold market-related questions.
- Project-aware responses.
- Fallback responses when the Gemini API is unavailable.

### 6. ℹ️ About Project
- Project architecture.
- Data sources.
- Price calculation methodology.
- Technical information and limitations.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly, Matplotlib |
| Machine Learning | Scikit-learn, XGBoost |
| Financial Data | Yahoo Finance, yfinance |
| Generative AI | Google Gemini API |
| Web Framework | Streamlit |
| Environment | Python dotenv |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

---

## 📸 Project Screenshots

### Home Dashboard
![Home Dashboard](screenshots/home_dashboard.png)

### Live Gold Rates
![Live Gold Rates](screenshots/Live_Gold_Rate.png)

### Historical Price Analysis

![Historical Price Analysis](screenshots/Histrocial_Price_Analysis.png)

### AI Gold Assistant
![AI Gold Assistant](screenshots/AI_Gold_Assistant.png)

### Machine Learning Prediction
![ML Prediction](screenshots/ML%20Prediction/ML_Prediciton.png)

---

## 📈 Gold Price Calculation

The application estimates Indian gold values using international gold futures and USD/INR exchange rates.

**24K Gold Price:**

`(Gold USD per troy ounce × USD/INR) / 31.1034768`

**22K Gold:**

`24K Gold Price × 22 / 24`

**18K Gold:**

`24K Gold Price × 18 / 24`

These are indicative metal-value estimates, not verified retail jewellery prices.

---

## 🤖 Machine Learning Models

The project uses the following regression algorithms:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor
5. XGBoost Regressor (when available)

**Model evaluation metrics:**
- MAE – Mean Absolute Error
- RMSE – Root Mean Squared Error
- R² – Coefficient of Determination

---

## 📁 Project Structure

```text
Gold-Rate-AI-India/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── eda_charts/
│   └── market_data/
│
├── screenshots/
│   ├── home_dashboard.png
│   ├── Live_Gold_Rate.png
│   ├── Histrocial_Price_Analysis.png
│   ├── AI_Gold_Assistant.png
│   └── ML Prediction/
│
└── src/
    ├── __init__.py
    ├── ai_chatbot.py
    ├── analysis.py
    ├── data_collection.py
    ├── eda.py
    ├── next_day_prediction.py
    ├── prediction.py
    └── preprocessing.py
```

---

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/GaddeRamesh5236/Gold-Rate-AI-India.git
```

### Step 2: Open the project

```bash
cd Gold-Rate-AI-India
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Get your API key from Google AI Studio:

https://aistudio.google.com/apikey

**Security:** Never upload your `.env` file or API key to GitHub.

### Step 7: Run the application

```bash
python -m streamlit run app.py
```

Open:

http://localhost:8501

---

## 🌐 Live Deployment

The application is deployed using Streamlit Community Cloud.

🚀 Live Demo: https://gold-rate-ai-india.streamlit.app/

Deployment configuration:
- GitHub repository connected.
- Main branch: `main`.
- Main file: `app.py`.
- Dependencies: `requirements.txt`.
- Gemini API key: configured through Streamlit Secrets.

---

## ⚠️ Important Disclaimer

- Gold prices are indicative market-derived estimates.
- Yahoo Finance market data may be delayed.
- Prices exclude GST, making charges and local jewellery premiums.
- Machine Learning predictions are experimental and are not guaranteed to be accurate.
- This project is intended for educational and analytical purposes.

---

## 🎯 Project Objectives

- Build an end-to-end Data Science application.
- Collect and process financial market data.
- Perform data cleaning and EDA.
- Develop Machine Learning forecasting models.
- Create interactive dashboards using Streamlit.
- Integrate Generative AI using Google Gemini.
- Deploy a Python application to the cloud.

---

## 👨‍💻 Developer

**Gadde Ramesh**

B.Tech – Computer Science and Engineering

Technical Interests:
- Python Programming
- Data Analytics
- Data Science
- Machine Learning
- Generative AI
- Data Visualization

GitHub: https://github.com/GaddeRamesh5236

---

⭐ If you find this project interesting, please consider starring the repository!

**Thank you for visiting Gold Rate AI – India!**
