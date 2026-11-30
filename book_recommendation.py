
books = {
    "programming": [
        "Python Crash Course",
        "Automate the Boring Stuff",
        "Learn Python the Hard Way"
    ],
    "science": [
        "A Brief History of Time",
        "The Selfish Gene",
        "Cosmos"
    ],
    "fiction": [
        "The Alchemist",
        "Harry Potter",
        "The Hobbit"
    ],
    "motivation": [
        "Atomic Habits",
        "Think and Grow Rich",
        "The Power of Positive Thinking"
    ]
}

def recommend_books():
    print("===== BOOK RECOMMENDATION SYSTEM =====")

    print("\nAvailable Categories:")
    for category in books:
        print("-", category.title())

    choice = input("\nEnter your favorite category: ").lower().strip()

    if choice in books:
        print("\nRecommended Books for You:")

        for number, book in enumerate(books[choice], start=1):
            print(f"{number}. {book}")

    else:
        print("\nSorry! Category not found.")
        print("Please select an available category.")

recommend_books()
