
import json
import os
from datetime import datetime

FILE_NAME = "journal.json"

def load_entries():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_entries(entries):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(entries, file, indent=4)

def add_entry(entries):
    title = input("Enter journal title: ")
    content = input("Write your thoughts: ")

    entry = {
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "title": title,
        "content": content
    }

    entries.append(entry)
    save_entries(entries)
    print("Journal entry saved successfully!")

def view_entries(entries):
    if not entries:
        print("No journal entries found.")
        return

    for index, entry in enumerate(entries, start=1):
        print(f"\nEntry {index}")
        print("Date:", entry["date"])
        print("Title:", entry["title"])
        print("Content:", entry["content"])

def main():
    entries = load_entries()

    while True:
        print("\n===== PERSONAL JOURNAL =====")
        print("1. Add Entry")
        print("2. View Entries")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_entry(entries)
        elif choice == "2":
            view_entries(entries)
        elif choice == "3":
            print("Thank you for using Journal App!")
            break
        else:
            print("Invalid choice! Try again.")

main()
