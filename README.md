# Gold Rate AI – India

A beginner-friendly Streamlit project for collecting market data, estimating indicative gold metal values in INR per gram, exploring historical trends, comparing regression models, and optionally asking a Gemini-powered assistant questions.

## 1. What this project does

- Downloads daily COMEX gold futures (`GC=F`) and USD/INR (`USDINR=X`) data from Yahoo Finance.
- Calculates an indicative 24K metal value per gram.
- Estimates 22K and 18K values from purity ratios.
- Shows historical charts and summary statistics.
- Trains Linear Regression, Decision Tree, Random Forest and Gradient Boosting models. XGBoost is included when installed.
- Forecasts up to 14 days recursively.
- Supports Gemini assistant answers when an API key is configured.

## 2. Important price limitation

This project does **not** provide an official retail gold rate for every Indian city. The calculated value is a market-derived estimate based on COMEX futures and USD/INR. It excludes GST, making charges, jeweller margins, local premiums and other fees. Yahoo Finance data may be delayed or unavailable. ML forecasts are educational experiments, not investment advice.

## 3. Windows setup (VS Code / PowerShell)

Open the project folder in VS Code. In the terminal, run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Run the app:

```powershell
python -m streamlit run app.py
```

## 4. Optional Gemini setup

1. Copy `.env.example` to `.env`.
2. Add your Gemini API key after `GEMINI_API_KEY=`.
3. Restart Streamlit.

Without a key, the assistant displays a basic fallback explanation.

## 5. Run exploratory data analysis

```powershell
python -m src.eda
```

Charts are saved in `data/eda_charts/`.

## 6. Project structure

```text
Gold_Rate_AI_Project/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── data/
├── models/
└── src/
    ├── __init__.py
    ├── data_collection.py
    ├── preprocessing.py
    ├── analysis.py
    ├── prediction.py
    ├── ai_chatbot.py
    └── eda.py
```

## 7. How the conversion works

- 1 troy ounce = 31.1034768 grams
- 24K INR/gram = gold USD/troy ounce × USD/INR ÷ 31.1034768
- 22K estimate = 24K × 22/24
- 18K estimate = 24K × 18/24

## 8. Troubleshooting

- **`streamlit` command not found:** use `python -m streamlit run app.py`.
- **No market data:** check internet access, Yahoo Finance availability and try another historical period.
- **Gemini import/API issue:** update packages with `pip install --upgrade google-genai`; verify your key and model name.
- **Model training error:** choose at least one year of data so lag and rolling features have enough observations.
- **XGBoost unavailable:** the project can still train the other four models if XGBoost is not installed.

## 9. Deployment note

For Streamlit Community Cloud, push the project to a GitHub repository and set `GEMINI_API_KEY` in the app's Secrets section if you want the Gemini assistant. Do not upload your `.env` file or API key to GitHub.
