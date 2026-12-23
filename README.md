# 🪙 Gold Rate AI – India

### Real-Time Gold Rate Analysis, Machine Learning Prediction & Gemini AI Assistant

An end-to-end Data Science and Machine Learning project that collects international gold market data, converts it into indicative Indian gold values, performs historical analysis, compares machine learning models, and provides an AI-powered assistant using Google Gemini.

**🚀 Live Application:** https://gold-rate-ai-india.streamlit.app/

**💻 GitHub Repository:** https://github.com/GaddeRamesh5236/Gold-Rate-AI-India

---

## 📌 Project Overview

Gold Rate AI – India is an interactive Streamlit application designed to analyze gold market trends and estimate indicative gold values in Indian Rupees.

The application uses COMEX gold futures and USD/INR exchange-rate data from Yahoo Finance to calculate estimated 24K, 22K and 18K gold values per gram.

It also integrates Machine Learning models for experimental forecasting and Google Gemini for AI-powered question answering.

## ✨ Key Features

### 1. Home Dashboard
- Latest available indicative gold values.
- 24K, 22K and 18K gold rates.
- USD/INR exchange rate.
- Historical price changes.
- Interactive gold price trend visualization.

### 2. Live Gold Rates
- Indicative gold values per gram.
- Gold values per 10 grams.
- Different gold purity calculations.
- Downloadable market data CSV.

### 3. Historical Analysis
- Daily, weekly and monthly analysis.
- Historical gold price trends.
- Statistical summaries.
- Historical market data visualization.

### 4. Machine Learning Prediction
- Train and compare multiple regression models.
- Model performance evaluation.
- MAE, RMSE and R² comparison.
- Experimental gold price forecasting.
- Adjustable forecast horizon.

### 5. AI Gold Assistant
- Google Gemini API integration.
- Gold purity explanations.
- Gold market analysis.
- Project-related question answering.
- Basic fallback responses when Gemini is not configured.

### 6. About Project
- Project architecture.
- Gold price conversion methodology.
- Data source information.
- Important limitations.

---

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Plotly, Matplotlib |
| Machine Learning | Scikit-learn, XGBoost |
| Financial Data | Yahoo Finance, yfinance |
| Generative AI | Google Gemini API |
| Web Framework | Streamlit |
| Environment | Python dotenv |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## 📊 Gold Price Calculation

The application converts international gold prices into indicative Indian Rupee values.

**24K Gold Price (INR per gram):**

`Gold USD per troy ounce × USD/INR ÷ 31.1034768`

**22K Gold:**

`24K Gold Price × 22/24`

**18K Gold:**

`24K Gold Price × 18/24`

These calculations estimate metal value and do not represent verified retail jewellery prices.

## 🤖 Machine Learning Models

The project includes regression algorithms for gold price forecasting:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- XGBoost Regressor (where available)

Model performance is evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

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
│   └── eda_charts/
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

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/GaddeRamesh5236/Gold-Rate-AI-India.git
```

### Step 2: Open the project directory

```bash
cd Gold-Rate-AI-India
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Gemini API

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never upload your `.env` file or API key to GitHub.

### Step 7: Run the application

```bash
python -m streamlit run app.py
```

Open the local application:

`http://localhost:8501`

## 🌐 Deployment

This application is deployed using Streamlit Community Cloud.

**Live Project:** https://gold-rate-ai-india.streamlit.app/

## ⚠️ Important Disclaimer

- Gold values are indicative market-derived estimates.
- Yahoo Finance data may be delayed or temporarily unavailable.
- Rates exclude GST, making charges, local premiums and jeweller margins.
- Machine Learning forecasts are experimental and are not guaranteed to predict future prices accurately.
- This project is developed for educational and analytical purposes, not personalized investment advice.

## 🎯 Project Objectives

- Develop an end-to-end Data Science application.
- Understand financial market data collection.
- Perform data cleaning and exploratory data analysis.
- Apply Machine Learning regression algorithms.
- Build interactive dashboards using Streamlit.
- Integrate Generative AI using Google Gemini.
- Deploy a real-world Python application.

## 👨‍💻 Developer

**Gadde Ramesh**

B.Tech – Computer Science and Engineering

**Technical Interests:**
- Python Programming
- Data Analytics
- Data Science
- Machine Learning
- Generative AI
- Data Visualization

**GitHub:** https://github.com/GaddeRamesh5236

---

⭐ If you find this project interesting, consider starring the repository!

**Thank you for visiting Gold Rate AI – India!**
