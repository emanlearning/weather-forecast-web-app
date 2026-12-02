import streamlit as st
import plotly.express as px
from backend import get_data


st.title("Weather Forecast For The Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days: ", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
option = st.selectbox("Select data to view:",
                      ("temperature","sky"))
st.subheader(f"{option} for the next {days} days in {place}")

try:
    if place:
        filtered_data = get_data(place, days)

        if option == "temperature":
            temperature = [dic["main"]["temp"] for dic in filtered_data]
            temperature = [temp / 10 for temp in temperature]
            dates = [dic["dt_txt"] for dic in filtered_data]
            figure = px.line(x=dates, y=temperature, labels={"x": "Date", "y": "Temperatrues (C)"})
            st.plotly_chart(figure)

        if option == "sky":
            images = {"Clear": "images/clear.png", "Clouds": "images/cloud.png",
                      "Rain": "images/rain.png", "Snow": "images/snow.png"}
            sky_conditions = [dic["weather"][0]["main"] for dic in filtered_data]
            images_path = [images[condition] for condition in sky_conditions]
            print(images_path)
            st.image(images_path, width=170)

except KeyError:
    "this place doesn't exist"