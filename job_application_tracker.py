
import json
import os

FILE_NAME = "applications.json"

def load_applications():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_applications(applications):
    with open(FILE_NAME, "w") as file:
        json.dump(applications, file, indent=4)

def add_application(applications):
    company = input("Enter company name: ").strip()
    role = input("Enter job role: ").strip()

    if not company or not role:
        print("Company and role cannot be empty!")
        return

    status = "Applied"

    applications.append({
        "company": company,
        "role": role,
        "status": status
    })

    save_applications(applications)
    print("Application added successfully!")

def view_applications(applications):
    if not applications:
        print("No applications found.")
        return

    for index, app in enumerate(applications, start=1):
        print(f"\n{index}. Company: {app['company']}")
        print("   Role:", app["role"])
        print("   Status:", app["status"])

def update_status(applications):
    view_applications(applications)

    if not applications:
        return

    try:
        number = int(input("\nEnter application number: "))

        if 1 <= number <= len(applications):
            print("1. Applied")
            print("2. Interview")
            print("3. Selected")
            print("4. Rejected")

            choice = input("Choose new status: ")
            statuses = {
                "1": "Applied",
                "2": "Interview",
                "3": "Selected",
                "4": "Rejected"
            }

            if choice in statuses:
                applications[number - 1]["status"] = statuses[choice]
                save_applications(applications)
                print("Status updated!")
            else:
                print("Invalid status!")

        else:
            print("Invalid application number!")

    except ValueError:
        print("Please enter a valid number!")

def main():
    applications = load_applications()

    while True:
        print("\n===== JOB APPLICATION TRACKER =====")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Update Status")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_application(applications)
        elif choice == "2":
            view_applications(applications)
        elif choice == "3":
            update_status(applications)
        elif choice == "4":
            print("Good luck with your career!")
            break
        else:
            print("Invalid choice!")

main()
