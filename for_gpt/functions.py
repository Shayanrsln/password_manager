# password manager
from create_Db import con
import time
import getpass
from validator import password_validator
#connection
conn = con()
def type_print(text, delay=0.04):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def clear_screen():
    print("\033[H\033[J", end="")

def add_users():

    clear_screen()

    print("╔══════════════════════════════╗")
    print("║       CREATE ACCOUNT         ║")
    print("╚══════════════════════════════╝")

    username = input("\n👤 Username: ")


    while True:

        clear_screen()

        print("╔══════════════════════════════╗")
        print("║       CREATE ACCOUNT         ║")
        print("╚══════════════════════════════╝")

        print(f"\n👤 Username: {username}")

        print("\n🔐 MASTER password")
        print("   ✓ 8+ characters")
        print("   ✓ Uppercase letter")
        print("   ✓ Number")
        print("   ✓ Symbols")
        password = input("\n🔑 Password: ")


        if password_validator(password):
            conn.execute(
                "INSERT INTO users(name,password) VALUES(?,?)",
                (username,password)
            )

            conn.commit()

            clear_screen()
            print("✓ Account created successfully!")

            time.sleep(2)
            clear_screen()

            return True


        else:

            clear_screen()

            print("❌ Password too weak!")
            print("Please try again...")

            time.sleep(2)

def verify_revision():
    print("\n========== LOGIN ==========")

    username = input("👤 Username: ")
    password = getpass.getpass("🔑 Password: ")

    res = conn.execute(
        "SELECT id, password FROM users WHERE name = ?",
        (username,)
    )

    result = res.fetchone()

    if result is None:
        type_print("\n✗ Wrong username or password!")
        return None

    if password != result[1]:
        type_print("\n✗ Wrong username or password!")
        return None

    type_print("\n✓ Login successful!")

    return result[0]

def passwords():
    user_id = verify_revision()

    if user_id is None:
        return

    print("\n========== ADD PASSWORD ==========")

    app_name = input("📱 App name: ")
    password = input("🔐 Password: ")

    lwername = app_name.lower()

    conn.execute(
        "INSERT INTO passwords(usrid, app_name, pass) VALUES(?, ?, ?)",
        (user_id, lwername, password)
    )

    conn.commit()

    type_print("\n✓ Password saved successfully!")

def all_passwords():
    user_id = verify_revision()

    if user_id is None:
        return

    ress = conn.execute(
        "SELECT app_name, pass FROM passwords WHERE usrid = ?",
        (user_id,)
    )

    result = ress.fetchall()

    if len(result) == 0:
        print("\n⚠ No passwords stored!")
        return

    print("\n========== SAVED PASSWORDS ==========")

    for app, password in result:
        print("\n📱 App      :", app)
        print("🔑 Password :", password)

    print("\n=====================================")


def update_password():
    userid = verify_revision()

    if userid is None:
        return

    print("\n========== UPDATE PASSWORD ==========")

    input_app_name = input("📱 App name to change: ").strip().lower()
    new_pass = input("🔐 New password: ")
    confirm = input("🔁 Confirm new password: ")

    if new_pass != confirm:
        print("\n✗ Passwords do not match!")
        return

    cur = conn.execute(
        "SELECT * FROM passwords WHERE usrid = ? AND app_name = ?",
        (userid, input_app_name)
    )

    if cur.fetchone() is None:
        print("\n⚠ App not found!")
        return

    cur = conn.execute(
        "UPDATE passwords SET pass = ? WHERE usrid = ? AND app_name = ?",
        (new_pass, userid, input_app_name)
    )

    conn.commit()

    if cur.rowcount > 0:
        type_print("\n✓ Password changed successfully!")
    else:
        print("\n✗ Password was not updated.")


def delete_account():
    userid = verify_revision()

    if userid is None:
        return

    print("\n========== DELETE ACCOUNT ==========")
    print("⚠ WARNING: Your account and all saved passwords")
    print("⚠ will be permanently deleted!")

    confrim = input("\nAre you sure? (y/n): ")
    conflower = confrim.lower()

    if conflower == "y":
        conn.execute(
            "DELETE FROM users WHERE id = ?",
            (userid,)
        )

        conn.commit()

        type_print("\n⏳ Deleting... 40%")
        time.sleep(5)

        type_print("\n⏳ Deleting... 80%")
        time.sleep(5)

        type_print("\n✓ Deleting successfully!")

        print("\n👋 Goodbye!")

    else:
        print("\n✗ Delete cancelled.")
        return

def delete_row():
    userid = verify_revision()

    if userid is None:
        return

    ress = conn.execute(
        "SELECT id, app_name FROM passwords WHERE usrid = ?",
        (userid,)
    )

    result = ress.fetchall()

    if not result:
        print("\n⚠ No passwords stored!")
        return

    print("\n========== YOUR PASSWORDS ==========")

    for row in result:
        print(f"🆔 ID: {row[0]}   📱 App: {row[1]}")

    print("====================================")

    which = int(input("\nEnter ID you want to delete: "))

    cur = conn.execute(
        "DELETE FROM passwords WHERE id = ? AND usrid = ?",
        (which, userid)
    )

    conn.commit()

    if cur.rowcount:
        type_print("\n✓ Password deleted successfully!")
    else:
        print("\n✗ ID not found!")