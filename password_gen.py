#madule
import random
import re

#strengh checker
# ...

def generator():
# password Generator
    password = ""


#lists
    listupper = "QWERTYUIOPASDFGHJKLZXCVBNM"
    listlower = "qwertyuiopasdfghjklzxcvbnm"
    listnum = "123456789"
    sym = "!@#$%^&*()-"
    try:
        pass_len = int(input("how many character u wand ?(numbers ONLY!!): "))
        pass_ask = input("what u wanna add? hint:up/low/num/sym: ")

#spliter
        check = pass_ask.split("/")

        lists = ""


        if "up" in check:
            lists += listupper

        if "low" in check:
            lists += listlower

        if "num" in check:
            lists += listnum

        if "sym" in check:
            lists += sym

        a = []

        for i in range(pass_len):
            x = random.choice(lists)
            a.append(x)
            
        fill = password.join(a)


        print(fill)
    except ValueError:
        print("pls enter number")
        generator()
    except IndexError:
        print("maybe wrong answer")
        generator()