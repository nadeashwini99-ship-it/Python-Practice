
import time

USERNAME = "ashwini"
PASSWORD = "python123"
MAX_ATTEMPTS = 3

attempts = 0

print("===== LOGIN SECURITY SYSTEM =====")

while attempts < MAX_ATTEMPTS:
    username = input("\nEnter username: ")
    password = input("Enter password: ")

    if username == USERNAME and password == PASSWORD:
        print("\nLogin successful!")
        print("Welcome,", username)
        break

    attempts += 1
    remaining = MAX_ATTEMPTS - attempts

    print("\nIncorrect username or password!")
    print("Attempts used:", attempts)
    print("Attempts remaining:", remaining)

    if remaining > 0:
        print("Please try again.")

else:
    print("\nAccount temporarily locked!")
    print("Too many failed login attempts.")

    for seconds in range(5, 0, -1):
        print("Try again after", seconds, "seconds...")
        time.sleep(1)

    print("Demo lock period completed.")
