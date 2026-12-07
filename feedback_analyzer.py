
def feedback_analyzer():
    feedbacks = []

    print("===== STUDENT FEEDBACK ANALYZER =====")

    while True:
        name = input("\nEnter student name (or 'done'): ")

        if name.lower() == "done":
            break

        try:
            rating = int(input("Rate our teaching (1-5): "))

            if rating < 1 or rating > 5:
                print("Please enter rating between 1 and 5.")
                continue

            comment = input("Enter your feedback: ")

            feedbacks.append({
                "name": name,
                "rating": rating,
                "comment": comment
            })

        except ValueError:
            print("Please enter a valid number!")

    if not feedbacks:
        print("\nNo feedback received.")
        return

    total = sum(item["rating"] for item in feedbacks)
    average = total / len(feedbacks)

    print("\n===== FEEDBACK REPORT =====")
    print("Total Responses:", len(feedbacks))
    print("Average Rating:", round(average, 2), "/ 5")

    print("\nIndividual Feedback:")

    for item in feedbacks:
        print("\nName:", item["name"])
        print("Rating:", item["rating"])
        print("Comment:", item["comment"])

    if average >= 4:
        print("\nOverall Result: Excellent!")
    elif average >= 3:
        print("\nOverall Result: Good!")
    else:
        print("\nOverall Result: Needs Improvement.")

feedback_analyzer()
