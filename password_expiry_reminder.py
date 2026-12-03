
from datetime import datetime, timedelta

def password_reminder():
    print("===== PASSWORD EXPIRY REMINDER =====")

    password_name = input("Enter account name: ")

    try:
        date_text = input("Enter password creation date (DD-MM-YYYY): ")
        created_date = datetime.strptime(date_text, "%d-%m-%Y")

        today = datetime.today()
        expiry_days = 90

        if created_date.date() > today.date():
            print("Error: Date cannot be in the future!")
            return

        expiry_date = created_date + timedelta(days=expiry_days)
        days_used = (today.date() - created_date.date()).days
        days_left = (expiry_date.date() - today.date()).days

        print("\n===== PASSWORD REPORT =====")
        print("Account:", password_name)
        print("Created On:", created_date.strftime("%d-%m-%Y"))
        print("Days Used:", days_used)

        if days_left > 0:
            print("Days Left:", days_left)
            print("Status: Password is still valid.")
        elif days_left == 0:
            print("Status: Password expires today!")
        else:
            print("Status: Password has expired!")
            print("Please consider changing it.")

    except ValueError:
        print("Invalid date! Please use DD-MM-YYYY format.")

password_reminder()
