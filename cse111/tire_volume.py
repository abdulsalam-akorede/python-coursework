import math 
from datetime import datetime

# Author: Abdulsalam Akorede
# Purpose: Calculate the volume of a tire based on user input and record the details in a log file
# Creativity: I added a feature that asks the user if they want to purchase the tire.
# If they agree, the program collects their name and phone number and saves it
# along with the tire details (date, width, aspect ratio, diameter, and volume)
# into the volumes.txt file. If they decline, the program exits with a message.


# have the user enter a tire width in mm
width = int(input("Enter the width of the tire in mm (ex 205): "))

# have the user enter the aspect ratio of the tire
aspect_ratio = int(input("Enter the aspect ratio of the tire (ex 60): "))

# have the user enter the diameter of the wheel in inches
diameter = int(input("Enter the diameter of the wheel in inches (ex 15): "))

# Calculate the volume of the tire
numerator = math.pi * width**2 * aspect_ratio * (width * aspect_ratio + 2540 * diameter)
volume = numerator / 10000000000

print(f"The approximate volume is {volume:.2f} liters")

# Get current date

current_date = datetime.now()


with open("volumes.txt", "at") as file:
    print(f"{current_date:%Y-%m-%d}, {width}, {aspect_ratio}, {diameter}, {volume:.2f}", file=file)

# Creativity 
purchase = input("Do you want to buy the tire with the dimensions you entered? ").lower()

if purchase == "yes":
    phone_no = input("Enter your phone number: ")
    customer_name = input("Enter your name: ")
    
    with open("volumes.txt", "at") as file:
        print(f"Customer: {customer_name}, Phone: {phone_no}", file=file)
    
    print("Thanks for your patronage.")
else:
    print("We will be expecting you next time.")