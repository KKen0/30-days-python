print("Day 5 - Level 1\n***************")

# 1 - Created an empty list
emp_list = []

# 2 - List containing more than 5 items which  are games
games = ["Warframe", "GoW", "Valorant", "Ghost of Tsushima", "The Ascent", "Counter Strike 2", "Batman Arkham Origins"]

# 3 - Length of games List
print(len(games), "\n")

# 4 - Getting first, middle, and last item of list
mid1 = len(games) // 2
print(games[0], games[mid1], games[-1], "\n")

# 5 - Created mixed data types list
mixed_data_types = ["Kali", 23, 5.7, False, "11 Kalpana Colony"]

# 6 - Created a list of IT Companies
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]

# 7 - Print the both list
print(mixed_data_types, "\n")
print(it_companies, "\n")

# 8 - Print the number of companies in the list
print(len(it_companies), "\n")

# 9 - Print the first, middle, last company
mid2 = len(it_companies) // 2
print(it_companies[0], it_companies[mid2], it_companies[-1], "\n")

# 10 - Print the modify list of IT Companies
print(it_companies)
it_companies[0] = 'NVIDIA'
it_companies[-1] = 'Meta'
print(it_companies, "\n")

# 11 - Add IT Company to the list
it_companies.append("Anthropic")
print(it_companies, "\n")

# 12 - Add IT Company in the middle of the list
it_companies.insert(mid2, "Vanguard")
print(it_companies, "\n")

# 13 - Changing IT Company names to UpperCase
print(it_companies[mid2].upper(), "\n")

# 14 - Join the companies with a string
print('#;  '.join(it_companies), "\n")

# 15 - Checking if a certain company exists in the list
print('NVIDIA' in it_companies)
print('Disney' in it_companies, "\n")

# 16 - Sorting the list
it_companies.sort()
print(it_companies, "\n")

# 17 - Reverse the list
it_companies.reverse()
print(it_companies, "\n")

# 18 - Slice out first 3 companies from list
print(it_companies[0:3], "\n")

# 19 - Slice out last 3 companies from list

print(it_companies[-3:], "\n")

# 20 - Slice out middle companies from list
mid3 = len(it_companies) // 2
print(it_companies[mid3:mid3 + 1], "\n")

# 21 - Remove the first IT Company
it_companies.pop(0)
print(it_companies, "\n")

# 22 - Remove the middle IT company
mid4 = len(it_companies) // 2
del it_companies[mid4 - 1:mid4 + 1]
print(it_companies, "\n")

# 23 - Remove the last IT company
it_companies.pop(-1)
print(it_companies, "\n")

# 24 - Remove all IT companies
it_companies.clear()
print(it_companies, "\n")

# 25 - Destroy the IT companies
del it_companies

# 26 - Join the lists
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
DevOps = front_end + back_end
print(DevOps, "\n")

# 27 - Copy, join, and assign list
full_stack = DevOps.copy()
full_stack.insert(5, 'Python')
full_stack.insert(6, 'SQL')
print(full_stack, "\n")

print("Day 5 - Level 2\n***************")
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# Sorting the list and find the min and max age
ages.sort()
print(min(ages))
print(max(ages), "\n")

# Adding the min and max age to the list
min_age = min(ages)
max_age = max(ages)
ages.append(min_age)
ages.append(max_age)
ages.sort()
print(ages, "\n")

# Find the median age
median = len(ages) // 2
print(ages[median], "\n")

# Find the average age
average = sum(ages) / len(ages)
print(average, "\n")

# Find the range of ages
print(max_age - min_age, "\n")

# Compare
min_difference = abs(min_age - average)
max_difference = abs(max_age - average)
print(min_difference > max_difference, "\n")

countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];
# Find the middle country(countries) from the list
mid5 = len(countries) // 2
print(countries[mid5], "\n")

# Divide the countries list into two equal lists
middle = (len(countries) + 1) // 2
first_half = countries[:middle]
second_half = countries[middle:]
print(first_half)
print(second_half)