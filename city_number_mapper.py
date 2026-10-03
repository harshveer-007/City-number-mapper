import json

cities = {}
cities_2 = {}

def user_input(a): 
    if isinstance(a, str):
       a = type_check(a) 

def type_check(b):
    if b.isdigit():
        b = int(b)
        display(b)
        return b
    elif b.isalnum():
        print("Error!")

def display(c):
    if c in cities:
        print(cities[c] + " is registered and assigned the number " + str(c))
    else:
        print("No city is registered at this number: " + str(c) + "\nTo register your city, Please follow the below instructions: ")
        city_check()
        
def city_check():
    d = input("Enter a city to be registered: ").strip().title()
    e = (max(cities.keys(), default = 0))
    if e == len(cities):
        if d.isalpha():
            cities[e + 1] = d
            print(cities)
        else:
            print("Error!")

try:
    with open("cities_mapping.json") as city_map:
        cities = json.load(city_map)
except:
    with open("cities_mapping.json", "w") as city_map:
        json.dump(cities, city_map) 

for o, p in cities.items():
    if o.isdigit():
        o = int(o)
        cities_2[o] = p

cities = cities_2               

while True:
    a = input("Enter a number: ").title().strip()  
    if a != "0":
        user_input(a)
    else: 
        print("Run Terminated!")
        with open("cities_mapping.json", "w") as city_map:
            json.dump(cities, city_map)
        break