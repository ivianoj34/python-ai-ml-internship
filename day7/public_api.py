import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def get_json(url, timeout=8):
    request = Request(url, headers={"User-Agent": "Python-Internship-Task"})
    try:
        with urlopen(request, timeout=timeout) as response:
            if response.status != 200:
                print("Unexpected HTTP status:", response.status)
                return None
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        print(f"API returned HTTP {error.code}: {error.reason}")
    except URLError as error:
        print("Network/API error:", error.reason)
    except TimeoutError:
        print("The API request timed out.")
    except json.JSONDecodeError:
        print("The API returned invalid JSON.")
    return None


def show_weather():
    try:
        latitude = float(input("Latitude (example 13.08): "))
        longitude = float(input("Longitude (example 80.27): "))
    except ValueError:
        print("Latitude and longitude must be numbers.")
        return

    query = urlencode(
        {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        }
    )
    data = get_json(f"https://api.open-meteo.com/v1/forecast?{query}")
    if data and "current" in data:
        current = data["current"]
        print("Temperature:", current.get("temperature_2m"), "°C")
        print("Humidity:", current.get("relative_humidity_2m"), "%")
        print("Wind speed:", current.get("wind_speed_10m"), "km/h")


def show_github_user():
    username = input("GitHub username: ").strip()
    if not username:
        print("Username cannot be empty.")
        return

    data = get_json(f"https://api.github.com/users/{username}")
    if data:
        print("Login:", data.get("login"))
        print("Public repositories:", data.get("public_repos"))
        print("Followers:", data.get("followers"))


def main():
    while True:
        print("\\n--- PUBLIC API MENU ---")
        print("1. Open-Meteo weather (no API key)")
        print("2. GitHub public user details (no API key)")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            show_weather()
        elif choice == "2":
            show_github_user()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
