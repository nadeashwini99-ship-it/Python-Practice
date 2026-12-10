
def study_planner():
    subjects = []

    print("===== SMART STUDY PLANNER =====")

    while True:
        subject = input("\nEnter subject name (or 'done'): ")

        if subject.lower() == "done":
            break

        try:
            hours = float(input("How many hours will you study? "))

            if hours <= 0:
                print("Please enter hours greater than zero.")
                continue

            subjects.append({
                "subject": subject,
                "hours": hours
            })

            print("Subject added successfully!")

        except ValueError:
            print("Please enter a valid number.")

    if not subjects:
        print("\nNo study plan created.")
        return

    total_hours = sum(item["hours"] for item in subjects)

    print("\n===== YOUR DAILY STUDY PLAN =====")

    for index, item in enumerate(subjects, start=1):
        print(f"{index}. {item['subject']} - {item['hours']} hours")

    print("\nTotal Study Hours:", total_hours)

    if total_hours >= 6:
        print("Great! You have planned a productive day.")
    else:
        print("Good start! Keep learning every day.")


study_planner()
