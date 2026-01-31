import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime

# Google logo URL
GOOGLE_LOGO_URL = "https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_92x30dp.png"

# Set page config
st.set_page_config(
    page_title="Google Stock Tracker",
    page_icon="📈",
    layout="wide"
)

# Sidebar with logo
with st.sidebar:
    st.image(GOOGLE_LOGO_URL, width=150)
    st.markdown("---")
    
    st.header("⚙️ Settings")
    
    symbol = st.selectbox(
        "Select Stock Symbol",
        ["GOOGL", "GOOG"],
        index=0
    )
    
    period = st.selectbox(
        "Time Period",
        ["1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y"],
        index=5
    )
    
    chart_type = st.radio(
        "Chart Type",
        ["Line", "Candlestick"],
        horizontal=True
    )
    
    st.markdown("---")
    st.caption("Data updates every 5 minutes")

# Main content
st.title(" Google Stock Price Tracker")
st.markdown("---")

try:
    # Get stock data
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period=period)
    
    if hist.empty:
        st.error("No data available")
    else:
        # Current price
        current_price = hist['Close'].iloc[-1]
        prev_price = hist['Close'].iloc[-2] if len(hist) > 1 else current_price
        change = current_price - prev_price
        change_pct = (change / prev_price) * 100
        
        # Display metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                f"{symbol} Price",
                f"${current_price:.2f}",
                f"{change:.2f} ({change_pct:.2f}%)"
            )
        
        with col2:
            st.metric("Volume", f"{hist['Volume'].iloc[-1]:,}")
        
        with col3:
            st.metric("Range", 
                     f"${hist['Low'].iloc[-1]:.2f} - ${hist['High'].iloc[-1]:.2f}")
        
        # Chart
        fig = go.Figure()
        
        if chart_type == "Candlestick":
            fig.add_trace(go.Candlestick(
                x=hist.index,
                open=hist['Open'],
                high=hist['High'],
                low=hist['Low'],
                close=hist['Close'],
                name=symbol
            ))
        else:
            fig.add_trace(go.Scatter(
                x=hist.index,
                y=hist['Close'],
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
            st.dataframe(hist)
            
            # Download
            csv = hist.to_csv()
            st.download_button(
                "Download CSV",
                csv,
                f"{symbol}_data.csv",
                "text/csv"
            )

except Exception as e:
    st.error(f"Error: {str(e)}")

# Footer
st.markdown("---")
st.caption("© 2024 Google Stock Tracker | Not financial advice")