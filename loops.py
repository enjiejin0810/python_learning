# i = 0
# while i != 3:
#     print("meow")
#     i += 1

#Q1
# name = input("camelCase: ")

# print("snake_case: ",end="")
# 
# for c in name:
#     if c.isupper():
#         print("_" + c.lower(), end="")
#     else:
#         print(c,end="")

# print()

# #Q2:
# amount_due = 50

# while amount_due > 0:
#     print("Amount Due:", amount_due)
#     insert = int(input("Insert Coin: "))

#     #判断硬币是否符合要求
#     if insert==25 or insert==10 or insert==5:
#         amount_due -= insert

# print("Change Owed: ", -amount_due)

#Q3:
# def new_func():
#     text = input("Input: ")
#     vowels = "aeiouAEIOU"

#     print("Output: ", end="")

#     for c in text:
#         if c not in vowels:
#             print(c, end="")

#     print()

# new_func()

#Q4
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s)<2 or len(s)>6:
        return False

    if not s[0:2].isalpha():
        return False

    if not s.isalnum():
        return False

    #for 
    return True

main()