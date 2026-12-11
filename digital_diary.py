
import json
import os
import getpass
from datetime import datetime

FILE_NAME = "my_diary.json"
PASSWORD = "python123"

def load_entries():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_entries(entries):
    with open(FILE_NAME, "w") as file:
        json.dump(entries, file, indent=4)

def add_entry(entries):
    note = input("\nWrite your diary entry: ")

    entry = {
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "note": note
    }

    entries.append(entry)
    save_entries(entries)
    print("Diary entry saved!")

def view_entries(entries):
    if not entries:
        print("No diary entries found.")
        return

    print("\n===== MY DIARY =====")

    for entry in entries:
        print("\nDate:", entry["date"])
        print("Note:", entry["note"])

def main():
    print("===== PASSWORD PROTECTED DIARY =====")

    password = getpass.getpass("Enter diary password: ")

    if password != PASSWORD:
        print("Incorrect password!")
        return

    entries = load_entries()

    while True:
        print("\n1. Add Entry")
        print("2. View Entries")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_entry(entries)

        elif choice == "2":
            view_entries(entries)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

main()
