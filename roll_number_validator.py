
import re

def validate_roll_number():
    print("===== ROLL NUMBER VALIDATOR =====")

    roll = input("Enter your roll number: ").strip().upper()

    # Format: CS2026001
    pattern = r"^CS\d{7}$"

    if re.match(pattern, roll):
        print("\nValid Roll Number!")
        print("Your Roll Number:", roll)
    else:
        print("\nInvalid Roll Number!")
        print("Correct format: CS2026001")

def main():
    while True:
        validate_roll_number()

        choice = input("\nCheck another? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you!")
            break

main()
