num1 = int(input("enter your value1 :"))
num2 = int(input("enter your value2 :"))
num3 = int(input("enter your value3 :"))

if num1 == num2 == num3:
    print("all values are equal")
elif num3 < num2 and num3 < num1:
    print(f"num3 is smaller")
elif num2 < num3 and num2 < num1:
    print(f"num1 is smaller")
elif num1 < num3 and num1 < num2:
    print(f"num1 is smaller")
else:
    print("nothing")
