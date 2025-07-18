import sys

def get_weather(city):
    print(f"Fetching weather for: {city}")

def main():
    city = sys.argv[1] if len(sys.argv) > 1 else "London"
    get_weather(city)

if __name__ == "__main__":
    main()

def format_output(data):
    return f"Temperature: {data.get('temp')}°C"
