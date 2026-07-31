# password manager
from create_Db import con

conn = con()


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

    conn.execute(
        "INSERT INTO passwords(usrid, app_name, pass) VALUES(?, ?, ?)",
        (user_id, app_name, password)
    )
    conn.commit()

    print("Password saved successfully")

def all_passwords():
    user_id = verify_revision()

    ress = conn.execute("SELECT app_name,pass FROM passwords where usrid = ?",(user_id,))


    result = ress.fetchall()
    if len(result) == 0:
        print("no password Stored!!!")