# ----- Password Generator -----

import random
import re

# strength checker
# ...

def generator():

    password = ""

    # Character Lists
    listupper = "QWERTYUIOPASDFGHJKLZXCVBNM"
    listlower = "qwertyuiopasdfghjklzxcvbnm"
    listnum = "123456789"
    sym = "!@#$%^&*()-"

    try:
        print("\n========== 🔐 PASSWORD GENERATOR ==========\n")

        pass_len = int(input("📏 Password length (numbers only): "))

        if pass_len <= 0:
            print("\n❌ Password length must be greater than 0.\n")
            return generator()

        pass_ask = input(
            "🧩 Character types (up/low/num/sym)\n"
            "➡ Example: up/low/num\n"
            "➜ Your choice: "
        )

        # Split user input
        check = pass_ask.split("/")

        # Valid options
        valid = ["up", "low", "num", "sym"]

        # Check invalid inputs
        for item in check:
            if item not in valid:
                print(f"\n❌ Invalid option: '{item}'")
                print("💡 Available options: up / low / num / sym\n")
                return generator()

        lists = ""

        if "up" in check:
            lists += listupper

        if "low" in check:
            lists += listlower

        if "num" in check:
            lists += listnum

        if "sym" in check:
            lists += sym

        if lists == "":
            print("\n⚠️ Please choose at least one character type.")
            print("💡 Example: up/low/num\n")
            return generator()

        a = []

        for i in range(pass_len):
            x = random.choice(lists)
            a.append(x)

        fill = password.join(a)

        print("\n========== ✅ GENERATED PASSWORD ==========\n")
        print(f"🔑 {fill}\n")

    except ValueError:
        print("\n❌ Password length must be a number.\n")
        return generator()