#Day 2: 30 Days of Python Programming

# Exercises: Level 1
from datetime import date
from operator import add
import math

first_name = "Kevin"
last_name = "D."
full_name = f"{first_name} {last_name}"

country = "United States of America"
city = "Orlando"

age = 23
current_year = date.today().year

is_married = False
is_true = True
is_light_on = False

one_line = f"{first_name} {last_name} {country} {city} {age} {current_year} {is_married} {is_true} {is_light_on}"

# Exercises: Level 2
print(type(first_name))
print(type(last_name))
print(type(country))
print(type(city))
print(type(age))
print(type(current_year))
print(type(is_married))
print(type(is_light_on))
print(type(is_true))

print(len(first_name))
print(len(last_name))

num_one = 5
num_two = 4

print(add(num_one, num_two))
print(num_one - num_two)
print(num_one * num_two)
print(num_one / num_two)
print(num_two % num_one)
print(num_two // num_one)

radius_circle = 30
area_of_circle = math.pi * radius_circle ** 2
circum_of_circle = 2* math.pi * radius_circle
print(area_of_circle)
print(circum_of_circle)

radius_circle = input("Enter radius of circle: ")
print(area_of_circle)

first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
country = input("Enter country: ")
age = input("Enter age: ")
print(f"First Name: {first_name}, "
      f"Last Name: {last_name}, "
      f"Country: {country}, "
      f"{age}")