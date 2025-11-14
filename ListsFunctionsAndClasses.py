""" 
Stephen Littman
ListsFunctionsAndClasses.py
11/13/2025

This app has a parent class called Vehicle that contains the attribute of vehicle type.
It also has a child class called Automobile, 
which will inherit the attributes from Vehicle and will also contain the attributes for: 
year, make, model, doors (2 or 4), roof (solid or sun roof).

This app accepts a user's input for a car.
This app stores "car" into the vehicle type in the Vehicle super class.
This app asks the user for the year, make, model, doors, and type of roof of the car.
The app then stores the data in an instance of Automobile.
This app will then output the information.

Variables:
car - an instance of the Automobile class
vehicle_type - stores the type of vehicle
year - stores the year of the automobile
make - stores the make of the automobile
model - stores the model of the automobile
doors - stores the number of doors of the automobile
roof - stores the type of roof of the automobile
"""


# Vehicle Parent class
class Vehicle:
    # Initialize Vehicle with the vehicle type attribute
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type


# Automobile Child class
class Automobile(Vehicle):
    # Initialize Automobile with the inherited Vehicle attributes and its attributes
    def __init__(self, year, make, model, doors, roof):
        super().__init__("Car")
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof


# Main function
def main():
    # Get input from user
    print("\n------ Please enter the following information about the car ------")
    year = input("What is the year of the car: ")
    make = input("What is the make of the car: ")
    model = input("What is the model of the car: ")
    doors = input("How many doors does the car have (2 or 4): ")
    roof = input("What type of roof does the car have (solid or sun roof): ")

    # Instantiate an Automobile object
    car = Automobile(year, make, model, doors, roof)

    # Print the vehicle information
    print("\nVehicle Details:")
    print(f"Vehicle type: {car.vehicle_type}")
    print(f"Year: {car.year}")
    print(f"Make: {car.make}")
    print(f"Model: {car.model}")
    print(f"Number of doors: {car.doors}")
    print(f"Type of roof: {car.roof}\n")


# Run the main function if this file is executed
if __name__ == "__main__":
    main()



"""
# Example Input

------ Please enter the following information about the car ------
What is the year of the car: 2020
What is the make of the car: Honda
What is the model of the car: Civic
How many doors does the car have (2 or 4): 4
What type of roof does the car have (solid or sun roof): Solid


# Example Output

Vehicle Details:
Vehicle type: Car
Year: 2020
Make: Honda
Model: Civic
Number of doors: 4
Type of roof: Solid


####################################################################################

# Example Input

------ Please enter the following information about the car ------
What is the year of the car: 1988
What is the make of the car: Cadillac              
What is the model of the car: Sedan DeVille
How many doors does the car have (2 or 4): 4
What type of roof does the car have (solid or sun roof): Solid


# Example Output

Vehicle Details:
Vehicle type: Car
Year: 1988
Make: Cadillac
Model: Sedan DeVille
Number of doors: 4
Type of roof: Solid

"""