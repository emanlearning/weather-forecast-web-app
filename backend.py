import requests

API_KEY = "94df516bebf7a13a7729699126c294e4"

def get_data(place, forecasted_days=None, kind=None):
    URL = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(URL)
    data = response.json()
    filtered_data = data["list"]
    nr_values = 8 * forecasted_days
    filtered_data = filtered_data[:nr_values]
    if kind == "temperature":
        filtered_data = [dic["main"]["temp"] for dic in filtered_data]
    if kind == "sky":
        filtered_data = [dic["weather"][0]["main"] for dic in filtered_data]

    return filtered_data

if __name__ == "__main__":
    print(get_data(place="Tokyo", forecasted_days=3, kind="sky"))