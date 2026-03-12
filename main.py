import streamlit as st
import plotly.express as px


st.title("Weather Forecast For The Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days: ", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
option = st.selectbox("Select dta to view:",
                      ("temperature","sky"))
st.subheader(f"{option} for the next {days} days in {place}")

def get_data(days):
    dates = ["2022-2-12", "2022-2-13", "2022-2-14"]
    temperatures = [10, 16, 12]
    temperatures = [days * i for i in temperatures]
    return dates, temperatures

d, s = get_data(days)

figure = px.line(x=d, y=s, labels={"x": "Date", "y": "Temperatrues (C)"})
st.plotly_chart(figure)