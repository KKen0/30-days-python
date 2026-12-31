#Exercise 1
string1 = ["Thirty", "Days", "Of", "Python"]
combine_string = " ".join(string1)
print(combine_string)

#Exercise 2
string2 = ["Coding", "For", "All"]
combine_string = " ".join(string2)
print(combine_string)

#Exercise 3
company = "Coding For All"
#Exercise 4
print(company)
#Exercise 5
print(len(company))
#Exercise 6
print(company.upper())
#Exercise 7
print(company.lower())
#Exercise 8
print(company.capitalize())
print(company.title())
print(company.swapcase())
##Exercise 9
print(company[:6])
#Exercise 10
print(company.find("Coding"))
#Exercise 11
print(company.replace("Coding", "Python"))
#Exercise 15-17
print(company[0], "This is the character at index 0")
print(company[-1], "This is the character at last index")
print(company[10], "This is the character at index 10")
#Exercise 20 - 22
sub_string = "C"
print(company.index(sub_string), "This is the First occurrence of C")
sub_string2 = "F"
print(company.index(sub_string2), "This is the First occurrence of F")
#Exercise 12
string3 = "Python for Everyone"
print(string3.replace("Everyone", "All"))

#Exercise 13
print(company.split(" "))

#Exercise 14
companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(companies.split(", "))

#Exercise 18
acronym1 = ""
for word in string3.split(" "):
    acronym1 += word[0].upper()
print(acronym1)

#Exercise 19
acronym2 = ""
for word in company.split(" "):
    acronym2 += word[0].upper()
print(acronym2)

#Exercise 23, 24, 26, 27
sen = 'You cannot end a sentence with because because because is a conjunction'
first_word = 'because'
print(sen.find(first_word))
print(sen.rindex(first_word))
start = sen.find(first_word)
end = sen.rfind(first_word) + 8
print(sen[start:end])
print(sen.find(first_word))
print(sen[start:end])

#Exercise 28, 29
string3 = 'Coding For All'
sub_string1 = 'Coding'
sub_string2 = 'coding'
print(string3.startswith(sub_string1))
print(string3.endswith(sub_string2))

#Exercise 30
string4 = '   Coding For All      '
print(string4.strip())

#Exercise 31
print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

#Exercise 32
python_lib = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print("# ".join(python_lib))

#Exercise 33
print("I am enjoying this challenge.\nI just wonder what is next.")

#Exercise 34
print("Name\t\tAge\tCountry\tcity\nAsabeneh\t250\tFinland\tHelsinki")

#Exercise 35
radius = 10
area = 3.14 * radius ** 2
print(f"The area of circle with radius {radius} is {area} meters square.")

#Exercise 36
a = 8
b = 6
add = a + b
sub = a - b
mul = a * b
div = a / b
mod = a % b
floor = a // b
power = a ** b
print(f"{a} + {b} = {add}\n"
      f"{a} - {b} = {sub}\n"
      f"{a} * {b} = {mul}\n"
      f"{a} / {b} = {div:.2f}\n"
      f"{a} % {b} = {mod}\n"
      f"{a} // {b} = {floor}\n"
      f"{a} ** {b} = {power}\n")