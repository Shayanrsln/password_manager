# password manager
from create_Db import con
import time
#connection
conn = con()


def type_print(text, delay=0.04):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def add_users():
    x = input("whats ur name? : ")
    y = input("enter password : ")

    conn.execute(
        "INSERT INTO users(name, password) VALUES(?, ?)",
        (x, y)
    )
    conn.commit()

#test
def verify_revision():
    username = input("whats ur name?: ")
    password = input("enter your password: ")

    res = conn.execute(
        "SELECT id, password FROM users WHERE name = ?",
        (username,)
    )

    result = res.fetchone()

    if result is None:
        print("user or password is wrong")
        return None

    if password != result[1]:
        print("user or password is wrong")
        return None

    print("login successfully")
    return result[0]
#test

def passwords():
    user_id = verify_revision()

    if user_id is None:
        return

    app_name = input("whats ur app name?: ")
    password = input("enter password: ")
    lwername = app_name.lower()
    conn.execute(
        "INSERT INTO passwords(usrid, app_name, pass) VALUES(?, ?, ?)",
        (user_id, lwername, password)
    )
    conn.commit()

    print("Password saved successfully")

# def all_passwords():
    # user_id = verify_revision()

    # ress = conn.execute("SELECT app_name,pass FROM passwords where usrid = ?",(user_id,))


    # result = ress.fetchall()
    # if len(result) == 0:
    #     print("no password Stored!!!")
def all_passwords():
    user_id = verify_revision()

    if user_id is None:
        return

    ress = conn.execute(
        "SELECT app_name, pass FROM passwords WHERE usrid = ?",(user_id,))
    result = ress.fetchall()

    if len(result) == 0:
        print("no password Stored!!!")
        return
    
    for app, password in result:
        print(f"App: {app} | Password: {password}")
def update_password():
    userid = verify_revision()

    if userid is None:
        return

    input_app_name = input("What's the app you want to change?: ").strip().lower()
    new_pass = input("Enter new password: ")
    confirm = input("Confirm new password: ")

    if new_pass != confirm:
        print("Passwords do not match!")
        return

    # بررسی وجود برنامه
    cur = conn.execute(
        "SELECT * FROM passwords WHERE usrid = ? AND app_name = ?",
        (userid, input_app_name)
    )

    if cur.fetchone() is None:
        print("App not found!")
        return

    # آپدیت رمز
    cur = conn.execute(
        "UPDATE passwords SET pass = ? WHERE usrid = ? AND app_name = ?",
        (new_pass, userid, input_app_name)
    )

    conn.commit()

    if cur.rowcount > 0:
        print("Password changed successfully!")
    else:
        print("Password was not updated.")


def delete_account():
    userid = verify_revision()
    print("\n if u confirm your account permanently deleted and all data has been removed!!!")
    confrim = input("are you sure ?(Y/n): ")
    conflower = confrim.lower()
    if conflower == "y" :
        conn.execute("DELETE FROM users WHERE id = ?",(userid,))
        conn.commit()
        type_print("deleting....  40%")
        time.sleep(5)
        type_print("deleting....  80%")
        time.sleep(5)
        type_print("deleting succsefully")
        print("\n GoodBYE!")
    else:
        return




def delete_row():
    userid = verify_revision()

    ress = conn.execute(
        "SELECT id, app_name FROM passwords WHERE usrid = ?",(userid,))
    result = ress.fetchall()

    if not result:
        print("No password stored!")
        return

    print("\nYour passwords:")
    print("----------------")

    for row in result:
        print(f"ID: {row[0]}  |  App: {row[1]}")

    print("----------------")

    which = int(input("Enter ID you want to delete: "))

    cur = conn.execute(
        "DELETE FROM passwords WHERE id = ? AND usrid = ?",(which, userid))
    conn.commit()

    if cur.rowcount:
        type_print("Delete DONE!!")
    else:
        print("ID not found!")
