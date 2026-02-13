# n = int(input("enter your value"))

# try:
#     x = 5/0
# except ZeroDivisionError:
#     print("cannot divide by 0")

def divide(x, y):
    try:
        return x / y
    except ZeroDivisionError:
        return "Cannot divide by zero!"
    finally:
        print(" End of the code")
print(divide(5, 1))  # Output: Cannot divide by zero!
