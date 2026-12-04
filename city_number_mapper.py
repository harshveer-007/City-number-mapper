import json

cities = {}
cities1 = {}

def bcity():
    global cities
    with open("cities.json") as city:
        cities = json.load(city)
        ask_user()

def ask_user():
    print("What do you want to do?\n", "A. Start the program?\n", "B. To check the list of cities?\n", "C. Delete a city?")
    choose = input("Select Your option: ").capitalize()
    match choose:
        case "A":
            loop()
        case "B":
            print(cities)
            ask_user()
        case "C":
            del_city()
        case _:
            print("Program stopped!")

def del_city():
    ctd = usin()
    for key in cities.keys():
        if key == ctd:
            break
    del cities[ctd]
    store_city()
    bcity()
        
# usin takes user input

def usin():
    in_put = input("Enter a number: ").strip()
    return in_put

# loop ofcourse loops the code

def loop():
    while True:
        city_city()
        a = usin()
        if a != "0":
            usin_chty(a)
        else:
            ask_user()

def city_city():
    global cities
    for key, value in cities.items():
        if isinstance(key, str):
            key = int(key)
            cities1[key] = value

    cities = cities1

def usin_chty(b):
    if isinstance(b, str) and b.isdigit():
        con_ty(b)
    else:
        print("Error!")

def con_ty(c):
        c = int(c)
        display(c)

def display(d):
    if d in cities:
        print(cities[d], "is registered and assigned the number", str(d))
    else:
        print("No city is registered at this number:", str(d), "\nTo register your city, Please follow the below instructions.")
        reg_city()          

def reg_city():
    e = chemcities()
    f = ask_city()
    if cfdp(f) == False:
        cities[e + 1] = f
        print(cities)
        store_city()

def ask_city():
    h = input("Enter a city to be registered: ").strip().title()
    return h

# Checks emptiness of cities and if it is not empty it registers city normally...

def chemcities():
    g = len(cities)
    if g >= 0:
        return g

def cfdp(k):
    try:
        for i, j in cities.items():
            if j == k:
                print(f"The city {k} is already registered and assigned the number {i}")
                break
        return True if j == k else False 
    except UnboundLocalError:
        return False

def store_city():
    with open("cities.json", "w") as city:
        json.dump(cities, city)

bcity()