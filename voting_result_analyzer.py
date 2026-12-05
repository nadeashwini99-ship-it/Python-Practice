
def voting_system():
    candidates = {}

    print("===== VOTING RESULT ANALYZER =====")

    while True:
        print("\n1. Add Candidate")
        print("2. Cast Vote")
        print("3. View Results")
        print("4. Find Winner")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter candidate name: ").strip()

            if name and name not in candidates:
                candidates[name] = 0
                print("Candidate added!")
            else:
                print("Invalid or duplicate candidate!")

        elif choice == "2":
            if not candidates:
                print("Add candidates first!")
                continue

            print("\nCandidates:")
            for name in candidates:
                print("-", name)

            vote = input("Enter candidate name to vote: ").strip()

            if vote in candidates:
                candidates[vote] += 1
                print("Vote recorded successfully!")
            else:
                print("Candidate not found!")

        elif choice == "3":
            print("\n===== VOTING RESULTS =====")

            for name, votes in candidates.items():
                print(name, ":", votes, "votes")

        elif choice == "4":
            if not candidates:
                print("No candidates available!")
                continue

            highest = max(candidates.values())
            winners = [
                name for name, votes in candidates.items()
                if votes == highest
            ]

            if len(winners) == 1:
                print("Winner:", winners[0])
            else:
                print("It's a tie between:", ", ".join(winners))

            print("Total votes:", sum(candidates.values()))

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


voting_system()
