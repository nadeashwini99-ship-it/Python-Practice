
import os

def search_files():
    folder = input("Enter folder path: ").strip()
    keyword = input("Enter file name or keyword: ").strip().lower()

    if not os.path.isdir(folder):
        print("Folder not found!")
        return

    found_files = []

    for root, directories, files in os.walk(folder):
        for filename in files:
            if keyword in filename.lower():
                full_path = os.path.join(root, filename)
                found_files.append(full_path)

    print("\n===== SEARCH RESULTS =====")

    if found_files:
        for index, path in enumerate(found_files, start=1):
            print(f"{index}. {path}")

        print("\nTotal files found:", len(found_files))
    else:
        print("No matching files found.")


search_files()
