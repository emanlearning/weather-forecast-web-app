# Weather Forecast Web App

A simple interactive web application built with **Streamlit** and **Plotly** that displays weather forecasts for any city for up to 5 days.

## Features

- **City Search:** Enter any location to fetch its weather forecast.
- **Forecast Duration:** Choose between 1 to 5 forecast days using an interactive slider.
- **Temperature Chart:** View temperature trends (°C) over time on an interactive Plotly line chart.
- **Sky Conditions:** View visual weather icons (`Clear`, `Clouds`, `Rain`, `Snow`) for each forecasted interval.
- **API Key:** Take API Key and give you the data.

## Project Structure

    ├── images/             # Weather condition icons (clear.png, cloud.png, rain.png, snow.png)
    ├── .gitignore
    ├── README.md
    ├── backend.py          # Handles fetching and filtering weather forecast data
    └── main.py             # Streamlit frontend application

## Getting Started

### Prerequisites

- Python 3.x
- Streamlit
- Plotly
- Requests
- API Key from weather-api

### Installation & Running

1. Clone the repository:

       git clone https://github.com/emanlearning/weather-forecast-web-app.git
       cd weather-forecast-web-app

2. Install the required dependencies:

       pip install streamlit plotly requests

3. Get a API Key from weather API and put it in the backend.py.

5. Run the Streamlit app:

       streamlit run main.py

6. Open the local URL shown in your terminal (typically `http://localhost:8501`).

## Usage

1. Enter a city name in the **Place** input box.
2. Adjust the **Forecast Days** slider (1–5 days).
3. Choose **temperature** or **sky** from the dropdown menu to view the forecast chart or weather icons.
