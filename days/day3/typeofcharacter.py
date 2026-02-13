a = input("enter your value")

if ord(a) >= 65 and ord(a) <= 90:
    print(f'{a} is in uppercase')
elif ord(a) >= 97 and ord(a) <= 122:
    print(f'{a} is in lowercase')
elif a >= 1 and a <= 9:
    print(f'{a} is a number ')
else:
    print(f'{a} is a special character ')
