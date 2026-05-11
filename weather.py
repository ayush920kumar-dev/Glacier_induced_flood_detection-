import requests

API_KEY = 'YOUR_API_KEY'
CITY = 'Dehradun'


def get_weather():
    url = f'https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}'

    response = requests.get(url)
    data = response.json()

    return {
        'temperature': data['main']['temp'],
        'humidity': data['main']['humidity']
    }