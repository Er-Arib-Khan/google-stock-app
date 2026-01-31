import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Set page configuration
st.set_page_config(
    page_title="Google Stock",
    page_icon="📈",
    layout="wide"
)

# App title
st.title("📈 Google Stock Price")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("Settings")
    
    symbol = st.selectbox("Symbol", ["GOOGL", "GOOG"], index=0)
    period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=3)
    chart_type = st.radio("Chart Type", ["Line", "Candlestick"], horizontal=True)

# Get data without caching
try:
    ticker = yf.Ticker(symbol)
    data = ticker.history(period=period)
    
    if not data.empty:
        # Current price
        current_price = data['Close'].iloc[-1]
        prev_price = data['Close'].iloc[-2] if len(data) > 1 else current_price
        change = current_price - prev_price
        change_pct = (change / prev_price) * 100
        
        # Display metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Current Price", f"${current_price:.2f}", 
                     f"{change:.2f} ({change_pct:.2f}%)")
        with col2:
            st.metric("Volume", f"{data['Volume'].iloc[-1]:,}")
        with col3:
            st.metric("High/Low", f"${data['High'].max():.2f}", 
                     f"${data['Low'].min():.2f}")
        
        # Chart
        fig = go.Figure()
        
        if chart_type == "Candlestick":
            fig.add_trace(go.Candlestick(
                x=data.index,
                open=data['Open'],
                high=data['High'],
                low=data['Low'],
                close=data['Close'],
                name=symbol
            ))
        else:
            fig.add_trace(go.Scatter(
                x=data.index,
                y=data['Close'],
                mode='lines',
                name='Price',
                line=dict(color='blue', width=2)
            ))
        
        fig.update_layout(
            title=f"{symbol} Stock Price",
            xaxis_title="Date",
            yaxis_title="Price (USD)",
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Data table
        with st.expander("View Data"):
            st.dataframe(data)
            
            # Download
            csv = data.to_csv()
            st.download_button(
                "📥 Download CSV",
                csv,
                f"{symbol}_data.csv",
                "text/csv"
            )
    else:
        st.error("No data available")
        
except Exception as e:
    st.error(f"Error: {str(e)}")

st.caption("Data from Yahoo Finance")