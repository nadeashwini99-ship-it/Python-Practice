
import json
import os

FILE_NAME = "my_dictionary.json"

def load_dictionary():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_dictionary(dictionary):
    with open(FILE_NAME, "w") as file:
        json.dump(dictionary, file, indent=4)

def main():
    dictionary = load_dictionary()

    while True:
        print("\n===== PERSONAL DICTIONARY =====")
        print("1. Add New Word")
        print("2. Search Word")
        print("3. View All Words")
        print("4. Delete Word")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            word = input("Enter word: ").strip().lower()
            meaning = input("Enter meaning: ").strip()

            if word and meaning:
                dictionary[word] = meaning
                save_dictionary(dictionary)
                print("Word saved successfully!")
            else:
                print("Word and meaning cannot be empty.")

        elif choice == "2":
            word = input("Enter word to search: ").strip().lower()

            if word in dictionary:
                print("Meaning:", dictionary[word])
            else:
                print("Word not found!")

        elif choice == "3":
            if dictionary:
                for word, meaning in sorted(dictionary.items()):
                    print(word, ":", meaning)
            else:
                print("Dictionary is empty.")

        elif choice == "4":
            word = input("Enter word to delete: ").strip().lower()

            if word in dictionary:
                del dictionary[word]
                save_dictionary(dictionary)
                print("Word deleted successfully!")
            else:
                print("Word not found!")

        elif choice == "5":
            print("Thank you for using Dictionary App!")
            break

        else:
            print("Invalid choice! Try again.")

main()
