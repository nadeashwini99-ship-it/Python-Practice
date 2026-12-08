
from datetime import datetime

def water_tracker():
    total_glasses = 0
    daily_goal = 8

    print("===== WATER INTAKE TRACKER =====")
    print("Daily goal:", daily_goal, "glasses")

    while True:
        print("\n1. Add Water")
        print("2. View Progress")
        print("3. Reset Tracker")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                glasses = int(input("How many glasses did you drink? "))

                if glasses <= 0:
                    print("Please enter a positive number.")
                    continue

                total_glasses += glasses
                print("Water intake added successfully!")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "2":
            remaining = max(0, daily_goal - total_glasses)

            print("\n===== DAILY PROGRESS =====")
            print("Date:", datetime.now().strftime("%d-%m-%Y"))
            print("Total glasses:", total_glasses)
            print("Remaining glasses:", remaining)

            if total_glasses >= daily_goal:
                print("Congratulations! Daily goal completed!")
            else:
                print("Keep going!")

        elif choice == "3":
            total_glasses = 0
            print("Tracker has been reset.")

        elif choice == "4":
            print("Thank you for using Water Tracker!")
            break

        else:
            print("Invalid choice. Try again.")

water_tracker()
