cities = {}

# usin takes user input

def usin():
    in_put = input("Enter a number: ").strip()
    return in_put

# loop ofcourse loops the code

def loop():
    while True:
        a = usin()
        if a != "0":
            usin_chty(a)
        else:
            print("Run Terminated!")
            break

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

def ask_city():
    h = input("Enter a city to be registered: ").strip().title()
    return h

# Checks emptiness of cities and if it is not empty it registers city normally...

def chemcities():
    g = len(cities)
    if g >= 0:
        return g

def reg_city():
    e = chemcities()
    f = ask_city()
    if cfdp(f) == False:
        cities[e + 1] = f
        print(cities)

def cfdp(k):
    try:
        for i, j in cities.items():
            if j == k:
                print(f"The city {k} is already registered and assigned the number {i}")
                break
        return True if j == k else False 
    except UnboundLocalError:
        return False
           
loop()