import json
from datetime import datetime

with open("tips.json", "r") as file:
    data = json.load(file)

name = input("Enter your name: ")

print(f"\nHello {name}! Welcome to Smart Student Assistant")

while True:
    print("\n----- MENU -----")
    print("1. Generate Study Tip")
    print("2. Generate Motivation Quote")
    print("3. Display Current Date & Time")
    print("4. Exit")

    choice = input("Enter your choice: ")

    result = ""

    if choice == "1":
        result = data["study_tips"][0]
        print("\nStudy Tip:", result)

    elif choice == "2":
        result = data["motivation_quotes"][0]
        print("\nMotivation Quote:", result)

    elif choice == "3":
        result = str(datetime.now())
        print("\nCurrent Date & Time:", result)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
        continue

    with open("output.txt", "a") as file:
        file.write(result + "\n")