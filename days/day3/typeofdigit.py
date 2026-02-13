n = int(input("enter value in nuumber fomrat : "))

if 0 <= n <=9:
    print(f'{n} is a single digit number')
if 10 <= n <=99:
    print(f'{n} is a double digit number')
if 100<= n <=999:
    print(f'{n} is a triple digit number')
else:
    print("some other values")