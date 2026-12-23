from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_collection import fetch_market_data, make_purity_rates
from src.analysis import summarize
from src.prediction import train_models, forecast_next_days
from src.ai_chatbot import answer_question

st.set_page_config(page_title="Gold Rate AI | India", page_icon="🪙", layout="wide")

st.title("🪙 Gold Rate AI – India")
st.caption("Indicative market-derived gold values, historical analysis, machine-learning forecasts and an AI assistant.")

@st.cache_data(ttl=900, show_spinner=False)
def load_data(period: str) -> pd.DataFrame:
    df = fetch_market_data(period=period)
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date").reset_index(drop=True)

with st.sidebar:
    st.header("Project navigation")
    page = st.radio(
        "Choose a page",
        ["Home Dashboard", "Live Gold Rates", "Historical Analysis",
         "ML Prediction", "AI Gold Assistant", "About Project"]
    )
    period = st.selectbox("Historical data range", ["1y", "2y", "5y", "10y"], index=2)
    st.caption("Market data cache: 15 minutes. Yahoo Finance data may be delayed.")

try:
    with st.spinner("Loading gold and USD/INR market data..."):
        data = load_data(period)
    if data.empty:
        st.error("No market data was returned. Try again later or choose another period.")
        st.stop()
    latest = data.iloc[-1]
    rates = make_purity_rates(float(latest["gold_inr_gram"]))
    stats = summarize(data)
    last_date = pd.to_datetime(latest["date"]).strftime("%d %b %Y")
except Exception as exc:
    st.error(f"Could not load market data: {exc}")
    st.warning(
        "Unable to retrieve market data. "
        "Check your internet connection, DNS settings, "
        "and Yahoo Finance availability."
    )
    st.info(
        "Please try again later. Historical CSV data can be used "
        "as a fallback if configured."
    )
    st.stop()

market_context = (
    f"Latest available market-data date: {last_date}. "
    f"Indicative 24K value: ₹{rates['24K']:,.2f}/gram; "
    f"22K: ₹{rates['22K']:,.2f}/gram; 18K: ₹{rates['18K']:,.2f}/gram. "
    f"USD/INR: {float(latest['usdinr']):.4f}. "
    "Source proxies: COMEX gold futures GC=F and USDINR=X. "
    "These are indicative metal-value estimates, not verified local jeweller quotes."
)

if page == "Home Dashboard":
    st.subheader("Market overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("24K · ₹/gram", f"₹{rates['24K']:,.2f}")
    c2.metric("22K · ₹/gram", f"₹{rates['22K']:,.2f}")
    c3.metric("18K · ₹/gram", f"₹{rates['18K']:,.2f}")
    c4.metric("USD/INR", f"{float(latest['usdinr']):.4f}")
    st.caption(f"Latest available data date: {last_date}")
    st.metric("Change over selected period", f"{stats['change_pct']:+.2f}%",
              f"₹{stats['change_inr_g']:+,.2f} per gram")
    fig = px.line(data, x="date", y="gold_inr_gram", title="Indicative 24K metal value (₹/gram)")
    fig.update_layout(xaxis_title="Date", yaxis_title="₹ per gram")
    st.plotly_chart(fig, width="stretch")
    st.info("Rates exclude GST, making charges, local premiums and jeweller-specific adjustments.")

elif page == "Live Gold Rates":
    st.subheader("Latest indicative gold values")
    rows = []
    for purity, value in rates.items():
        rows.append({"Purity": purity, "Per gram (₹)": round(value, 2),
                     "Per 10 grams (₹)": round(value * 10, 2)})
    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
    st.caption(f"Based on the latest available market data: {last_date}. This is not a live retail quote.")
    st.download_button("Download market data CSV", data.to_csv(index=False).encode("utf-8"),
                       file_name="gold_market_data.csv", mime="text/csv")

elif page == "Historical Analysis":
    st.subheader("Historical price analysis")
    frequency = st.selectbox("Chart frequency", ["Daily", "Weekly", "Monthly"])
    rule = {"Daily": "D", "Weekly": "W", "Monthly": "ME"}[frequency]
    chart_data = data.set_index("date")["gold_inr_gram"].resample(rule).mean().dropna().reset_index()
    fig = px.line(chart_data, x="date", y="gold_inr_gram",
                  title=f"{frequency} average indicative 24K value")
    fig.update_layout(xaxis_title="Date", yaxis_title="₹ per gram")
    st.plotly_chart(fig, width="stretch")
    st.write("Summary statistics")
    st.dataframe(pd.DataFrame([stats]), width="stretch", hide_index=True)
    st.write("Most recent observations")
    st.dataframe(data.tail(30).sort_values("date", ascending=False),
                 width="stretch", hide_index=True)

elif page == "ML Prediction":
    st.subheader("Machine-learning forecast")
    st.warning("Forecasts are experimental estimates based on historical market data, not financial advice.")
    if st.button("Train and compare ML models", type="primary"):
        with st.spinner("Training models..."):
            try:
                models, metrics, featured = train_models(data)
                st.session_state["gold_models"] = models
                st.session_state["gold_metrics"] = metrics
                st.session_state["gold_featured"] = featured
                st.success("Training completed.")
            except Exception as exc:
                st.error(f"Model training failed: {exc}")

    if "gold_metrics" in st.session_state:
        st.write("Model comparison (lower MAE/RMSE is better; higher R² is generally better)")
        st.dataframe(st.session_state["gold_metrics"], use_container_width=True, hide_index=True)
        model_names = list(st.session_state["gold_models"].keys())
        selected_model = st.selectbox("Select model", model_names)
        days = st.slider("Forecast horizon (days)", 1, 14, 7)
        if st.button("Generate forecast"):
            forecast = forecast_next_days(data, st.session_state["gold_models"][selected_model], days)
            st.dataframe(forecast, use_container_width=True, hide_index=True)
            fig = px.line(forecast, x="date", y="predicted_24k_inr_g",
                          title=f"{selected_model}: forecast (₹/gram)")
            st.plotly_chart(fig, use_container_width=True)
            st.caption("For future dates, the latest USD gold and USD/INR values are held constant in the feature assumptions.")

elif page == "AI Gold Assistant":
    st.subheader("Ask the Gold Assistant")
    st.caption("Uses Gemini when GEMINI_API_KEY is configured; otherwise provides a basic project-aware response.")
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    for item in st.session_state.chat_history:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])
    prompt = st.chat_input("Ask about gold rates, purity, trends or this project...")
    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        response = answer_question(prompt, market_context)
        st.session_state.chat_history.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)

else:
    st.subheader("About this project")
    st.markdown("""
    **Main features**
    - Collects daily COMEX gold futures and USD/INR market data using Yahoo Finance.
    - Converts USD per troy ounce to an indicative INR per gram value.
    - Estimates 22K and 18K values using purity ratios.
    - Displays historical trends and compares regression models.
    - Offers an optional Gemini-powered question-answering assistant.

    **Conversion**

    `24K INR/gram = Gold USD/ounce × USD/INR ÷ 31.1034768`

    `22K = 24K × 22/24` and `18K = 24K × 18/24`.

    **Important limitations:** These are market-derived estimates, not official city-wise retail prices.
    GST, making charges, jeweller margins, local premiums and other charges are excluded.
    Machine-learning predictions are experimental and should not be used as investment advice.
    """)
