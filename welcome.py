import requests
import random

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200


has_ticket = True
age = 18

if has_ticket:
    if age >= 18:
        print("You can watch the movie.")
    else:
        print("You are too young to watch the movie.")
else:
    print("You need a ticket to watch the movie.")


person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

person["age"]
person["name"]

# Dictionary of dictionaries
students = {
    "alice": {"age": 20, "grade": "A"},
    "bob": {"age": 21, "grade": "B"},
    "charlie": {"age": 19, "grade": "A"}
}

# Access nested data
print(students["alice"]["grade"])  # "A"
print(students["bob"]["age"])    # 21


# Empty set (careful!)
empty_set = set()  # NOT {} - that's a dict!

# Set with values - both ways work
numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "orange"])

# From a list (removes duplicates)
scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)  # {85, 90, 92}


counter = 0  # Global variable

def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1

increment()
increment()
increment()
increment()
increment()
increment()
print(counter)  # Should print 6


def get_min_max(numbers):
    return min(numbers), max(numbers)
result = get_min_max([5, 2, 8, 1, 9])
print(result)  



number = random.randint(1, 10)
choice = random.choice(["bananan", "apple", "watermelon", "pear"])

import os

current_dir = os.getcwd()
print(current_dir)

import json

data= {"name": "Alice", "age" : 12}
3 = json.dumps(data)


# Working with APIs is a common task in programming. Below is an example of how to use the Open-Meteo API to get the current temperature for a list of cities. The code first retrieves the coordinates for each city and then fetches the current temperature using those coordinates.
import requests

def get_coordinates(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    response = requests.get(url)
    data = response.json()

    latitude = data['results'][0]['latitude']
    longitude = data['results'][0]['longitude']

    return latitude, longitude


def get_weather(city):
    latitude, longitude = get_coordinates(city)

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(weather_url)
    data = response.json()

    temperature = data['current']['temperature_2m']

    return temperature


# Cities
cities = ["Paris", "London", "Tokyo", "Lagos"]

for city in cities:
    temp = get_weather(city)
    print(f"{city}: {temp}°C")




import requests

# latitude = 48.85
# longitude = 2.35

# url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# response = requests.get(url)
# data = response.json()

# temperature = data["current"]["temperature_2m"]
# print(f"The current temperature in Paris is {temperature}°C.")


# import requests

# def get_weather(latitude, longitude):
#     response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
#     data = response.json()
#     return data['current']['temperature_2m']

# # Get temperature for different cities
# paris_temp = get_weather(48.85, 2.35)
# london_temp = get_weather(51.50, -0.12)
# tokyo_temp = get_weather(35.68, 139.69)

# print(f"Paris: {paris_temp}°C")
# print(f"London: {london_temp}°C")
# print(f"Tokyo: {tokyo_temp}°C")

# latitude = 6.45
# longitude = 3.39

# url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# response = requests.get(url)
# data = response.json()
# temperature = data["current"]["temperature_2m"]
# print(f"The current temperature in Lagos is {temperature}°C.")

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']

lagos = get_weather(6.45, 3.39)
print(f"Lagos: {lagos}°C")