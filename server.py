from mcp.server.fastmcp import FastMCP
import requests
from typing import Optional

mcp = FastMCP("WeatherServer")

# Free weather API endpoint (Open-Meteo)
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"

@mcp.tool()
def hello(name: str) -> str:
    """Simple greeting tool."""
    return f"Hello {name}!"

@mcp.tool()
def get_weather(latitude: float, longitude: float) -> str:
    """
    Get current weather information for a given latitude and longitude.
    
    Args:
        latitude: The latitude coordinate
        longitude: The longitude coordinate
    
    Returns:
        Current weather information including temperature, humidity, and conditions
    """
    try:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
            "timezone": "auto"
        }
        
        response = requests.get(WEATHER_API_URL, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if "current" not in data:
            return "Error: Could not retrieve weather data"
        
        current = data["current"]
        
        # Weather code interpretation (WMO codes)
        weather_descriptions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            77: "Snow grains",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            85: "Slight snow showers",
            86: "Heavy snow showers",
            95: "Thunderstorm",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail"
        }
        
        weather_code = current.get("weather_code", 0)
        weather_description = weather_descriptions.get(weather_code, "Unknown")
        
        result = f"""
Current Weather at Latitude {latitude}, Longitude {longitude}:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Temperature: {current.get('temperature_2m', 'N/A')}°C
Humidity: {current.get('relative_humidity_2m', 'N/A')}%
Condition: {weather_description}
Wind Speed: {current.get('wind_speed_10m', 'N/A')} km/h
Time: {current.get('time', 'N/A')}
"""
        return result.strip()
        
    except requests.exceptions.Timeout:
        return "Error: API request timed out"
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to weather service"
    except requests.exceptions.HTTPError as e:
        return f"Error: HTTP {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def get_weather_by_location(location: str) -> str:
    """
    Get current weather for a city/location by name.
    
    Args:
        location: City name or location string (e.g., "London", "Tokyo", "New York")
    
    Returns:
        Current weather information for the specified location
    """
    try:
        # First, geocode the location to get coordinates
        geo_params = {
            "name": location,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        
        geo_response = requests.get(GEOCODING_API_URL, params=geo_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        
        if "results" not in geo_data or len(geo_data["results"]) == 0:
            return f"Error: Location '{location}' not found"
        
        result = geo_data["results"][0]
        latitude = result["latitude"]
        longitude = result["longitude"]
        city = result.get("name", location)
        country = result.get("country", "")
        
        # Now get weather for this location
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
            "timezone": "auto"
        }
        
        weather_response = requests.get(WEATHER_API_URL, params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data = weather_response.json()
        
        if "current" not in weather_data:
            return "Error: Could not retrieve weather data"
        
        current = weather_data["current"]
        
        weather_descriptions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            77: "Snow grains",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            85: "Slight snow showers",
            86: "Heavy snow showers",
            95: "Thunderstorm",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail"
        }
        
        weather_code = current.get("weather_code", 0)
        weather_description = weather_descriptions.get(weather_code, "Unknown")
        
        result = f"""
Current Weather in {city}, {country}:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Temperature: {current.get('temperature_2m', 'N/A')}°C
Humidity: {current.get('relative_humidity_2m', 'N/A')}%
Condition: {weather_description}
Wind Speed: {current.get('wind_speed_10m', 'N/A')} km/h
Time: {current.get('time', 'N/A')}
"""
        return result.strip()
        
    except requests.exceptions.Timeout:
        return "Error: API request timed out"
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to weather service"
    except requests.exceptions.HTTPError as e:
        return f"Error: HTTP {e.response.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    mcp.run()