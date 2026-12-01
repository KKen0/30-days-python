#Day 2: 30 Days of Python Programming

# Exercises: Level 1
from datetime import date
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

first_name, last_name, age = "Kevin", "D.", 23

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

if len(first_name) > len(last_name):
    print("First Name is longer than last name")
else:
      print("Last Name is longer than first name")

print("---------------------------------------------")
num_one = 5
num_two = 4

total =num_one + num_two
print(total)
print(num_one - num_two)
print(num_one * num_two)
print(num_one / num_two)
print(num_two % num_one)
print(num_one // num_two)
print("---------------------------------------------")

radius_circle = 30
area_of_circle = math.pi * radius_circle ** 2
circum_of_circle = 2* math.pi * radius_circle
print(area_of_circle)
print(circum_of_circle)

radius_circle = float(input("Enter radius of circle: "))
area_of_circle = math.pi * radius_circle ** 2
print(area_of_circle)

first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
country = input("Enter country: ")
age = input("Enter age: ")
print(f"First Name: {first_name}, "
      f"Last Name: {last_name}, "
      f"Country: {country}, "
      f"{age}")