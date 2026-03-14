import streamlit as st
import plotly.express as px
from backend import get_data


st.title("Weather Forecast For The Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days: ", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
option = st.selectbox("Select dta to view:",
                      ("temperature","sky"))
st.subheader(f"{option} for the next {days} days in {place}")


data = get_data(place, days, option)

d, s = get_data(days)

figure = px.line(x=d, y=s, labels={"x": "Date", "y": "Temperatrues (C)"})
st.plotly_chart(figure)