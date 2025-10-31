import streamlit as st
import yfinance as yf

st.title("Mi primer app en línea")

ticker = st.text_input("Ingrese el símbolo del ticker", value="AAPL")

if ticker:
    data = yf.download(ticker, period="1y")
    st.write(f"Datos de {ticker}:")
    st.dataframe(data.tail())

    st.subheader(f"Precio de cierre de {ticker} en el último año")
    st.line_chart(data["Close"])  # <- sin matplotlib


  

