def dic_cities():
    cities = {}
    return cities

# we want to ask the user for some options, depending on which opiton the user picks the code will run
def main():
    print("What would you like to do?\n", "A. Start the program?\n", "B. To check the list of cities?\n", "C. Delete a city?")
    choose = input("Select Your option: ").capitalize()
    match choose:
        case "A":
            start_prg()
        case "B":
            print_city()
        case "C":
            del_city()

# The below function starts the program if the user chooses option A
def start_prg():
    usin("Enter a Number to start registering city: ")

# Prints the list of city if the user chooses option B
def print_city():
    print(dic_cities())

# would allow the user to delete city if the user chooses opiton C
def del_city():
    usin("Enter a Number corresponding to the city you want to be deleted or removed: ")

# this function takes user input from any option selected and gives the desired output 
def usin(A):
    user_input = input(f"{A}")
    print(add_city_to_cities(user_input)) # Defining this function to add new cities, for now i am going to keep it simple..

# The function now adds the cities and their numbers but we want it to be repeptivie, that's out next goal.
def add_city_to_cities(num):
    cities = dic_cities()
    cities[num] = "Amritsar"
    return cities

if __name__ == "__main__":
    main()