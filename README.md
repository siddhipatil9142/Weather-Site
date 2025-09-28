Weather App

A simple weather website built using **Django, HTML, and CSS** that fetches real-time weather data from the **OpenWeatherMap API**.



Features
• Search for current weather by city name
• Displays temperature, weather condition, and humidity
• Clean and responsive UI
• Built with Django + HTML + CSS



Setup Instructions

1. Clone the Repository
```bash
git clone https://github.com/yourusername/weather_app.git
cd weather_app
```

2. Create and Activate Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Install Dependencies
```bash
pip install -r requirements.txt
```

4. Add Your API Key
- Sign up at [OpenWeatherMap](https://openweathermap.org/api).
- Get your API key.
- In `weather/views.py`, replace:
  ```python
  api_key = "YOUR_API_KEY"
  ```

5. Run the Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

---

Project Structure
```
weather_site/
├── manage.py
├── weather_site/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── weather/
    ├── views.py
    ├── urls.py
    ├── templates/
    │   └── weather/
    │       └── index.html
```


License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

