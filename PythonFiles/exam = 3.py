
cities = {
    'London': 5259,
    'Toronto': 550,
    'Paris': 982,
    'Chicago': 438,
    'Montreal': 584,
    'Rome': 3435,
}

best = ''
distance = 0
for city in cities:
    if cities[city] > distance:
        best = city
        distance = cities[city]
print(best, distance)