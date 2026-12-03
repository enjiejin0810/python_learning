#judge a value is odd or even 
# def main():
#     x = int(input("Input a number: "))
#     if is_even(x):
#         print("even")
#     else:
#         print("odd")

# def is_even(n):
#     if n%2 == 0:
#         return True
#     else:
#         return False

#main()

# name = input("What's your name? ")

# match name:
#     case "Jay" | "Jackey" | "Jake":
#         print("China")

#     case "Mike":
#         print("USA")

#     case _:
#         print("Poland")

# #Write a program that asks the user to enter an integer and determines whether it is positive, negative or zero.
# num = int(input("Enter an integer number: "))
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

# #Write a program that asks the user to enter an integer score and prints the corresponding grade.
# score = int(input("Enter an integer score: "))

# if 90 <= score <=100:
#     print("A") 
# elif 80 <= score <= 89:
#     print("B")
# elif 70 <= score <= 79:
#     print("C")
# elif 60 <= score <= 69:
#     print("D")
# elif 0 <= score <= 59:
#     print("F")
# else:
#     print("Invalid Score!")

# Write a program that checks whether an integer is divisible by both 3 and 5.

# 判断用户输入的整数能否同时被 3 和 5 整除。

# 要求：
# - 定义 main() 函数。
# - 定义 is_divisible(n) 函数。
# - is_divisible(n) 必须返回 True 或 False。
# - 在 main() 中根据返回值输出结果。
# - 尝试用最简洁的方式实现返回布尔值。
# def main():
#     x = int(input("enter: "))

#     if is_divisible(x) is True:
#         print("Yes,it can be divided by both 3 and 5")
#     else:
#         print("No, it can't be divided by both 3 and 5")

# def is_divisible(n):
#     return n % 3 == 0 and n % 5 == 0

# main()

def hello(name):
    print("Hello", name)

hello("David")
hello("Jack")