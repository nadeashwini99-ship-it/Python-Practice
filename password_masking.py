
import getpass

def password_system():
    print("===== PASSWORD MASKING SYSTEM =====")

    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")

    print("\n===== USER DETAILS =====")
    print("Username:", username)
    print("Masked Password:", "*" * len(password))

    if len(password) >= 8:
        print("Password Length: Strong")
    else:
        print("Password Length: Too Short")

    print("\nPassword masking completed!")

password_system()
