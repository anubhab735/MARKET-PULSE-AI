import streamlit as st
import pandas as pd
import plotly.express as px

from modules.stock_data import (
    get_stock_data,
    get_company_options
)

from modules.prediction import predict_stock_price

from modules.news_analysis import (
    get_stock_news,
    get_sentiment_summary
)

from modules.emotion_analysis import (
    analyze_emotions,
    get_emotion_summary
)

from modules.risk_analysis import analyze_risk

from modules.research_assistant import generate_research_report


# --------------------------------------------------
# WEBSITE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MarketPulse AI",
    page_icon="📈",
    layout="wide"
)

st.title("📈 MarketPulse AI")
st.subheader("AI-Powered Stock Market Research Dashboard")

st.info(
    "Educational project: Predictions and analysis are experimental "
    "and are not financial advice."
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.header("Stock Selection")

market = st.sidebar.selectbox(
    "Select Market",
    ["India", "USA"]
)

companies = get_company_options(market)

if companies is None or len(companies) == 0:
    st.error("No company list available.")
    st.stop()

company_name = st.sidebar.selectbox(
    "Select Company",
    companies
)

period = st.sidebar.selectbox(
    "Select Historical Period",
    ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
    index=3
)


# --------------------------------------------------
# FETCH STOCK DATA
# --------------------------------------------------

st.header(f"Company: {company_name}")

with st.spinner("Loading historical stock data..."):

    try:
        historical_data = get_stock_data(
            company_name,
            period,
            market
        )

        if historical_data is None or historical_data.empty:
            st.error("Unable to fetch stock data.")
            st.stop()

        latest_price = float(
            historical_data["Close"].iloc[-1]
        )

        first_price = float(
            historical_data["Close"].iloc[0]
        )

        price_change = latest_price - first_price

        percentage_change = (
            price_change / first_price
        ) * 100

        # --------------------------------------------------
        # HISTORICAL METRICS
        # --------------------------------------------------

        st.header("📊 Historical Stock Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Latest Closing Price",
            f"{latest_price:.2f}"
        )

        col2.metric(
            "Historical Change",
            f"{price_change:.2f}"
        )

        col3.metric(
            "Historical Change (%)",
            f"{percentage_change:.2f}%"
        )

        # --------------------------------------------------
        # STOCK PRICE CHART
        # --------------------------------------------------

        st.subheader("Historical Stock Price Chart")

        chart_data = historical_data.reset_index()

        fig = px.line(
            chart_data,
            x="Date",
            y="Close",
            title=f"{company_name} Historical Price"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # --------------------------------------------------
        # PREDICTION
        # --------------------------------------------------

        st.header("🤖 AI Stock Price Prediction")

        days = st.slider(
            "Prediction days",
            min_value=1,
            max_value=30,
            value=7
        )

        if st.button("Generate Prediction"):

            with st.spinner("Generating experimental prediction..."):

                prediction = predict_stock_price(
                    historical_data,
                    days=days
                )

                st.success("Prediction generated.")

                st.dataframe(
                    prediction,
                    use_container_width=True
                )

                prediction_fig = px.line(
                    prediction,
                    x="Date",
                    y="Predicted Price",
                    title="Experimental Predicted Prices"
                )

                st.plotly_chart(
                    prediction_fig,
                    use_container_width=True
                )

                st.warning(
                    "These are experimental model estimates, "
                    "not reliable forecasts."
                )

        # --------------------------------------------------
        # HISTORICAL DATA TABLE
        # --------------------------------------------------

        with st.expander("View Historical Stock Data"):

            st.dataframe(
                historical_data.tail(30),
                use_container_width=True
            )

        # --------------------------------------------------
        # NEWS ANALYSIS
        # --------------------------------------------------

        st.header("📰 Company News Analysis")

        if st.button("Fetch Latest News"):

            with st.spinner("Fetching company news..."):

                news_data = get_stock_news(
                    company_name,
                    market=market,
                    limit=15
                )

                if news_data is not None and not news_data.empty:

                    st.dataframe(
                        news_data,
                        use_container_width=True
                    )

                    sentiment_summary = get_sentiment_summary(
                        news_data
                    )

                    st.subheader("News Sentiment Summary")

                    st.write(sentiment_summary)

                else:
                    st.warning("No news articles found.")

        # --------------------------------------------------
        # EMOTION ANALYSIS
        # --------------------------------------------------

        st.header("😊 News Emotion Analysis")

        if st.button("Analyze News Emotions"):

            news_data = get_stock_news(
                company_name,
                market=market,
                limit=15
            )

            if news_data is not None and not news_data.empty:

                emotion_data = analyze_emotions(news_data)

                st.dataframe(
                    emotion_data,
                    use_container_width=True
                )

                st.subheader("Emotion Summary")

                st.write(
                    get_emotion_summary(emotion_data)
                )

            else:
                st.warning("No news available for emotion analysis.")

        # --------------------------------------------------
        # HISTORICAL RISK ANALYSIS
        # --------------------------------------------------

        st.header("⚠️ AI Historical Risk Analysis")

        if st.button("Run Risk Analysis"):

            risk_data = analyze_risk(historical_data)

            st.subheader(
                f"Historical Risk Level: {risk_data['Risk Level']}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Annualized Volatility",
                f"{risk_data['Annualized Volatility (%)']:.2f}%"
            )

            col2.metric(
                "Maximum Drawdown",
                f"{risk_data['Maximum Drawdown (%)']:.2f}%"
            )

            col3.metric(
                "Estimated Daily VaR (95%)",
                f"{risk_data['Estimated Daily VaR 95 (%)']:.2f}%"
            )

            st.info(risk_data["Explanation"])

            st.caption(
                "These measurements describe historical price fluctuations "
                "and do not guarantee future risk."
            )

        # --------------------------------------------------
        # AI RESEARCH ASSISTANT
        # --------------------------------------------------

        st.header("🧠 AI Research Assistant")

        st.write(
            "Generate a combined educational research report "
            "using historical stock data, news sentiment and risk analysis."
        )

        if st.button("Generate Company Research Report"):

            with st.spinner("Preparing company research report..."):

                research_news = get_stock_news(
                    company_name,
                    market=market,
                    limit=15
                )

                if research_news is None:
                    research_news = pd.DataFrame()

                if not research_news.empty:
                    research_sentiment = get_sentiment_summary(
                        research_news
                    )
                else:
                    research_sentiment = "No news sentiment available."

                research_risk = analyze_risk(historical_data)

                research_report = generate_research_report(
                    company_name,
                    historical_data,
                    research_news,
                    research_sentiment,
                    research_risk
                )

                st.success("Research report generated!")

                st.text_area(
                    "Company Research Report",
                    value=research_report,
                    height=500
                )

                st.download_button(
                    label="Download Research Report",
                    data=research_report,
                    file_name="MarketPulseAI_Research_Report.txt",
                    mime="text/plain"
                )

    except Exception as e:

        st.error(
            f"Something went wrong: {e}"
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "MarketPulse AI | Educational AI/ML Project | "
    "Not financial advice."
)
