# 📈 MarketPulse AI – AI-Powered Stock Market Intelligence Platform

**MarketPulse AI** is an AI-powered stock market intelligence platform designed to help users understand market trends, analyze stock movements, evaluate risks, and explore market sentiment.

The platform combines stock market data, AI-based price prediction, news sentiment analysis, emotion analysis, and risk assessment to provide a more comprehensive view of the stock market.

## 🌟 Key Features

### 1. 📊 Stock Market Analysis
- Supports Indian stock markets (NSE/BSE).
- Supports US stock markets (NASDAQ/NYSE).
- Access to a database of 500 Indian and 500 US companies.
- Historical stock price analysis.
- Interactive stock market charts.

### 2. 🤖 AI-Based Stock Price Prediction
- Predicts possible future stock price movements.
- Analyzes historical market trends.
- Helps users understand potential market direction.

### 3. 📰 News Sentiment Analysis
- Analyzes stock-related news.
- Identifies positive, negative, and neutral sentiment.
- Helps users understand how news may influence market behaviour.

### 4. 🧠 Advanced Emotion Analysis
- Uses Natural Language Processing (NLP).
- Identifies emotions expressed in financial news.
- Provides additional insights into market psychology.

### 5. ⚠️ Risk Analysis
- Evaluates potential stock market risks.
- Helps users understand uncertainty and market volatility.
- Provides additional information for informed decision-making.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Frontend and web application |
| Pandas | Data processing |
| NumPy | Numerical calculations |
| Plotly | Interactive visualizations |
| yfinance | Stock market data |
| NLP | News and emotion analysis |
| NRCLex | Emotion detection |

## 📂 Project Structure

```text
MarketPulseAI/
│
├── app.py
├── prepare_companies.py
├── requirements.txt
│
├── data/
│   ├── india_stocks.csv
│   └── usa_stocks.csv
│
└── modules/
    ├── stock_data.py
    ├── prediction.py
    ├── news_analysis.py
    └── risk_analysis.py
```

## 🚀 Installation and Setup

Follow these steps to run MarketPulse AI on your computer.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd MarketPulseAI
```

### Step 3: Create a Virtual Environment

```bash
py -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Launch the Application

Run the following command in your terminal:

```bash
python -m streamlit run app.py
```

### Step 7: Open the Website

After running the command, Streamlit will display a local URL:

```text
http://localhost:8501
```

Open this URL in your browser to access MarketPulse AI.

## 🌐 Live Website

**Streamlit Web Application:** 

[Click here to open MarketPulse AI]([YOUR_DEPLOYED_STREAMLIT_APP_URL](https://market-pulse-ai-zltkurgdzqr9qduhunxks6.streamlit.app/))

*Replace the placeholder above with your actual deployed Streamlit Community Cloud URL. The localhost address only works on your own computer.*

## 🎯 Project Objectives

- Make stock market information easier to understand.
- Combine stock prediction, news sentiment, emotion, and risk analysis in one platform.
- Provide users with additional insights into market behaviour.
- Explore how Artificial Intelligence can support financial analysis.
- Support analysis of both Indian and US stock markets.

## 💡 What Makes MarketPulse AI Different?

Traditional stock analysis often focuses mainly on historical prices and technical indicators.

MarketPulse AI aims to combine multiple dimensions of market intelligence:

- Historical stock market data.
- AI-based price prediction.
- Financial news sentiment.
- Human emotion analysis.
- Risk assessment.

This integrated approach helps users explore not only what is happening in the market but also what factors might be influencing it.

## 🔮 Future Improvements

- Real-time stock market monitoring.
- Improved machine learning prediction models.
- AI-powered market crash detection.
- Global economic and geopolitical event analysis.
- Personalized stock market dashboards.
- Advanced portfolio analysis.

## ⚠️ Disclaimer

MarketPulse AI is an educational and analytical project. Its predictions and analysis are experimental and may be inaccurate. It does not guarantee future stock performance and should not be treated as financial advice.

## 👨‍💻 Developed By

**Anubhab Sarkar**

B.Tech Student | AI & Machine Learning Enthusiast

**Project:** MarketPulse AI  
**Domain:** Artificial Intelligence | Machine Learning | Financial Technology (FinTech)

---

⭐ If you find this project interesting, consider giving the repository a star!
