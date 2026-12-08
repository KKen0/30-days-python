# Day 3: Operators
import math
from random import random

print("Exercise 1-3")
age = 23
height = 170.18
complex_num = 8+1j
print("--------------------\n")

print("Exercise 4: Area of Triangle")
b = int(input("Enter base of triangle: "))
h = int(input("Enter height of triangle: "))
area = int(0.5 * b * h)
print(f"The area of the triangle is {area}")
print("--------------------\n")

print("Exercise 5: Perimeter of Rectangle")
side_a = int(input("Enter side a: "))
side_b = int(input("Enter side b: "))
side_c = int(input("Enter side c: "))
perimeter = int(side_a + side_b + side_c)
print(f"The perimeter of the perimeter is {perimeter}")
print("--------------------\n")

print("Exercise 6: Area & Perimeter of Rectangle")
length = int(input("Enter length of rectangle: "))
width = int(input("Enter width of rectangle: "))
area = length * width
perimeter = 2 * (length + width)
print(f"The area of the rectangle is {area}")
print(f"The perimeter of the rectangle is {perimeter}")
print("--------------------\n")

print("Exercise 7: Area and Circumference of Circle")
r = float(input("Enter radius of circle: "))
area = math.pi * r * r
circumference = 2 * math.pi * r
print(f"The area of the circle is {area}")
print(f"The circumference of the circle is {circumference}")
print("--------------------\n")

print("Exercise 8-10: Slope, x and y intercept")
m1 = 2
b = -2
x = 0
y_intercept = m1 * x + b
x_intercept = (0 - b) / m1
print(m1)
print(y_intercept)
print(x_intercept)

x1, y1 = 2, 2
x2, y2 = 6, 10
m2 = (y2 - y1) / (x2 - x1)
euclidean_distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(m2)
print(euclidean_distance)

print(m1 == m2)
print("--------------------\n")

print("Exercise 11: Matching value of x and y")
for x in range(-10, 10):
    y = x ** 2 + 6 * x + 9
    if y == 0:
        print(f"{x} is the number that makes y = {0}")
print("--------------------\n")

print("Exercise 12-16: Words to check length and to check the word")
word1 = len("python")
word2 = len("dragon")
print(word1 > word2)
print(word1 < word2)
print(word1 == word2)
print(word1 != word2)

print("on" in "python" and "on" in "dragon")

print("jargon" in "I hope this course is not full of jargon.")

print("on" not in "python" and "on" not in "dragon")

word3 = len("python")
con_float = float(word3)
con_str = str(con_float)
print(con_float)
print(con_str)
print("--------------------\n")

print("Exercise 17-20: Words to check length and to check the word")
number = int(input("Enter a number: "))
if number % 2 != 0:
    print(f"{number} is a odd number")
else:
    print(f"{number} is an even number")

print(7 // 3 == int(2.7))

print(type("10") == type(10))

print("9.8" == 10)
print("--------------------\n")

print("Exercise 21-23: Words to check length and to check the word")
hours = float(input("Enter hours: "))
rate_per_hour = float(input("Enter rate per hour: "))
weekly_rate = hours * rate_per_hour
print(f"Your weekly earning is {weekly_rate}")

years = int(input("Enter number of years: "))
seconds_lived = int(years * 365 * 24 * 60 * 60)
print(f"You have lived for {seconds_lived} seconds")

n = 3
for n in range(1,6):
  print(n, 1, n, n**2, n**3)


