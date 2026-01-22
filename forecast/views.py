import requests
from django.shortcuts import render
from django.http import JsonResponse

API_KEY = '3f28790e56444f4a96b113450242111'
WEATHER_URL = 'https://api.weatherapi.com/v1/current.json'

# Home view for rendering weather data
def home(request):
    """
    Display weather information based on user input or geolocation.
    """
    query = request.GET.get('location', '').strip()
    latitude = request.GET.get('latitude', None)
    longitude = request.GET.get('longitude', None)
    context = {}

    if latitude and longitude:
        # Fetch weather using geolocation
        weather_params = {
            'key': API_KEY,
            'q': f"{latitude},{longitude}",
        }
        weather_response = requests.get(WEATHER_URL, params=weather_params)
        if weather_response.status_code == 200:
            weather_data = weather_response.json()
            context = {
                'city': weather_data['location']['name'],
                'region': weather_data['location']['region'],
                'country': weather_data['location']['country'],
                'temperature_c': weather_data['current']['temp_c'],
                'temperature_f': weather_data['current']['temp_f'],
                'condition': weather_data['current']['condition']['text'],
                'icon': weather_data['current']['condition']['icon'],
            }
        else:
            context['error'] = "Unable to fetch weather details using geolocation."
    elif query:
        # Fetch weather using text query (city, state, etc.)
        weather_params = {'key': API_KEY, 'q': query}
        weather_response = requests.get(WEATHER_URL, params=weather_params)
        if weather_response.status_code == 200:
            weather_data = weather_response.json()
            context = {
                'city': weather_data['location']['name'],
                'region': weather_data['location']['region'],
                'country': weather_data['location']['country'],
                'temperature_c': weather_data['current']['temp_c'],
                'temperature_f': weather_data['current']['temp_f'],
                'condition': weather_data['current']['condition']['text'],
                'icon': weather_data['current']['condition']['icon'],
            }
        else:
            context['error'] = "Location not found. Please refine your input."
    else:
        context['error'] = "Please enter a location or allow geolocation."

    return render(request, 'home.html', context)

# API view to return weather data in JSON format
def get_weather(request):
    """
    Return weather data in JSON format for the given location.
    """
    location = request.GET.get('location', '').strip()
    latitude = request.GET.get('latitude', None)
    longitude = request.GET.get('longitude', None)

    if latitude and longitude:
        # Fetch weather data using geolocation
        query = f"{latitude},{longitude}"
    elif location:
        # Fetch weather data using location string
        query = location
    else:
        return JsonResponse({"error": "Location not provided. Please specify a valid location or geolocation."}, status=400)

    weather_params = {'key': API_KEY, 'q': query}
    response = requests.get(WEATHER_URL, params=weather_params)

    if response.status_code == 200:
        return JsonResponse(response.json())
    else:
        return JsonResponse({"error": "Location not found or invalid API request."}, status=response.status_code)
