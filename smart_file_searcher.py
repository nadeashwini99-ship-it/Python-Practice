
import os

def search_file():
    folder = input("Enter folder path: ").strip()
    filename = input("Enter file name to search: ").strip()

    if not os.path.isdir(folder):
        print("Error: Folder does not exist!")
        return

    found = False

    print("\nSearching for file...\n")

    for root, dirs, files in os.walk(folder):
        for file in files:
            if filename.lower() in file.lower():
                full_path = os.path.join(root, file)
                print("File Found:", file)
                print("Location:", full_path)
                print("-" * 40)
                found = True

    if not found:
        print("No matching file found!")

search_file()
