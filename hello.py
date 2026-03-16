import requests
import pandas as pd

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

# def get_weather(latitude, longitude):
#     response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
#     data = response.json()
#     return data['current']['temperature_2m']

# lagos = get_weather(6.45, 3.39)
# print(f"Lagos: {lagos}°C")


# class Dog:
#     def __init__(self, name, breed):
#         self.name = name
#         self.breed = breed
# Jerry = Dog(name="Jerry", breed="Beagle")


# class APIConfig:
#     def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
#         self.api_key = api_key
#         self.model = model
#         self.max_tokens = max_tokens
#         self.base_url = "https://api.openai.com/v1"

# # Create different configurations
# # Using positional for required arg, named for optional
# dev_config = APIConfig("sk-dev-key", max_tokens=50)

# # Using all named arguments (clearest)
# prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# # Access the configuration
# print(dev_config.model)        # gpt-3.5-turbo
# print(prod_config.model)       # gpt-4
# print(prod_config.max_tokens)  # 1000

# class DataValidator:
#     def __init__(self):
#         self.errors = []
    
#     def validate_email(self, email):
#         if "@" not in email:
#             self.errors.append(f"Invalid email: {email}")
#             return False
#         return True
    
#     def validate_age(self, age):
#         if age < 0 or age > 150:
#             self.errors.append(f"Invalid age: {age}")
#             return False
#         return True
    
#     def get_errors(self):
#         return self.errors

# # Use the validator
# validators = DataValidator()

# # Notice: we don't pass self, just the email
# validators.validate_email(email="bad-email")
# validators.validate_age(age=200)

# # Or using positional arguments
# validators.validate_email("another-bad-email")
# validators.validate_age(150)

# print(validators.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']

# Parent Class - Genneral Class
class Animal:
    def __init__(self, name):
        self.name = name
    def eat(self):
        return f"{self.name} is eating"
    def sleep(self):
        return f"{self.name} is sleeping"
    
# Child class - specific animal
class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"

# Create a dog - using positional argument
my_dog = Dog("Buddy")
# Or with named argument
my_dog2 = Dog(name="Max")

# Dog can do animal things (inherited)
print(my_dog.eat())    # Buddy is eating
print(my_dog.sleep())  # Buddy is sleeping

# Dog can also do dog things
print(my_dog.bark())   # Buddy says woof!