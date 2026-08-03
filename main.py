from password_gen import generator
from functions import (
    add_users,
    passwords,
    all_passwords,
    update_password,
    delete_account,
    delete_row,
    type_print
)






def menu():
    while True:
        print("""
==============================
       PASSWORD MANAGER
==============================

1. Create account
2. Add password
3. Show passwords
4. Update password
5. Delete password
6. Delete account
7. Password gen
8. Exit

==============================
""")

        choice = input("Choose an option: ")

        if choice == "1":
            add_users()

        elif choice == "2":
            passwords()

        elif choice == "3":
            all_passwords()

        elif choice == "4":
            update_password()

        elif choice == "5":
            delete_row()

        elif choice == "6":
            delete_account()

        elif choice == "7":
            generator()

        elif choice == "8":
            type_print("\nGoodbye!")
            break

        else:
            print("\nInvalid option!")


if __name__ == "__main__":
    menu()