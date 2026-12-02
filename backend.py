import requests


# API Key of weather forecastapi
API_KEY = "xxxxxxxxxxxxxxxxxxxxxxxxxx"

def get_data(place, forecasted_days=None, kind=None):
    URL = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(URL)
    data = response.json()
    filtered_data = data["list"]
    nr_values = 8 * forecasted_days
    filtered_data = filtered_data[:nr_values]

    return filtered_data

if __name__ == "__main__":
    print(get_data(place="Tokyo", forecasted_days=3))
