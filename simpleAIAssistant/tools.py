
import requests
from datetime import datetime
from zoneinfo import ZoneInfo


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

TIMEOUT = 10


def get_location_details(city: str) -> dict:
    """
    Convert a city name into geographical coordinates
    and retrieve its timezone.
    """

    if not city or not city.strip():
        raise ValueError("City name cannot be empty.")

    response = requests.get(
        GEOCODING_URL,
        params={
            "name": city.strip(),
            "count": 1,
            "language": "en",
            "format": "json"
        },
        timeout=TIMEOUT
    )

    response.raise_for_status()

    data = response.json()

    results = data.get("results")

    if not results:
        raise ValueError(f"Could not find location: {city}")

    location = results[0]

    return {
        "name": location["name"],
        "country": location.get("country", "Unknown"),
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "timezone": location.get("timezone", "UTC")
    }


def get_weather(city: str) -> dict:
    """
    Retrieve current weather information for a city.
    """

    location = get_location_details(city)

    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "is_day,"
                "precipitation,"
                "weather_code,"
                "wind_speed_10m"
            ),
            "timezone": "auto"
        },
        timeout=TIMEOUT
    )

    response.raise_for_status()

    data = response.json()
    current = data.get("current", {})

    weather_codes = {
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
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with hail",
        99: "Thunderstorm with heavy hail"
    }

    weather_code = current.get("weather_code")

    return {
        "city": location["name"],
        "country": location["country"],
        "temperature_celsius": current.get("temperature_2m"),
        "feels_like_celsius": current.get("apparent_temperature"),
        "humidity_percent": current.get("relative_humidity_2m"),
        "wind_speed_kmh": current.get("wind_speed_10m"),
        "precipitation_mm": current.get("precipitation"),
        "condition": weather_codes.get(
            weather_code, "Unknown weather condition"
        ),
        "is_day": current.get("is_day"),
        "observed_at": current.get("time"),
        "timezone": data.get("timezone")
    }


def get_current_time(city: str) -> dict:
    """
    Get the current local date and time for a city.
    """

    location = get_location_details(city)

    timezone = ZoneInfo(location["timezone"])
    current_time = datetime.now(timezone)

    return {
        "city": location["name"],
        "country": location["country"],
        "timezone": location["timezone"],
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%I:%M:%S %p"),
        "day": current_time.strftime("%A"),
        "formatted_datetime": current_time.strftime(
            "%A, %d %B %Y, %I:%M:%S %p"
        )
    }


# --------------------------------------------------
# TOOL DEFINITIONS
# --------------------------------------------------
# These definitions are sent to the LLM.
# They describe which tools are available and
# what arguments each tool requires.

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": (
                "Get current weather information for a city, "
                "including temperature, humidity, wind speed, "
                "precipitation and weather conditions."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The city name, for example Bangalore."
                    }
                },
                "required": ["city"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": (
                "Get the current local date, time, day and timezone "
                "for a specified city."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The city name, for example Tokyo."
                    }
                },
                "required": ["city"],
                "additionalProperties": False
            }
        }
    }
]


# --------------------------------------------------
# TOOL REGISTRY
# --------------------------------------------------
# Maps the tool names generated by the LLM
# to actual Python functions.

AVAILABLE_FUNCTIONS = {
    "get_weather": get_weather,
    "get_current_time": get_current_time
}


def execute_tool(tool_name: str, arguments: dict) -> dict:
    """
    Execute the requested tool using its name and arguments.
    """

    function = AVAILABLE_FUNCTIONS.get(tool_name)

    if function is None:
        return {
            "error": f"Unknown tool: {tool_name}"
        }

    try:
        return function(**arguments)

    except Exception as error:
        return {
            "error": str(error)
        }
