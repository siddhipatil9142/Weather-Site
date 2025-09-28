import requests
from django.shortcuts import render

def home(request):
    city = request.GET.get('city')
    weather = None

    if city:
        api_key = "613dac3ccc26bac5e1a3cf57d49bff20"  # 🔑 put your OpenWeatherMap API key here
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url)
            data = response.json()

            if data.get("cod") != 200:  # error case
                weather = {"error": data.get("message", "City not found.")}
            else:
                weather = {
                    "condition": data["weather"][0]["description"].title(),
                    "temperature": f"{data['main']['temp']}°C",
                    "humidity": f"{data['main']['humidity']}%"
                }

        except Exception:
            weather = {"error": "Could not fetch weather. Please try again."}

    return render(request, "weather/index.html", {"weather": weather, "city": city})
