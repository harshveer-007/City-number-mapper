import json

cities = {}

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
                    
while True:
        user_input(a = input("Enter a number: ").title().strip())