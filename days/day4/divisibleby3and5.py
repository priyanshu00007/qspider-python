num = int(input("enter your number : "))

if num % 3 == 0 and num % 6 == 0:
    print("FIZZBIZZ")
elif num % 3 == 0:
    print(f'{num} is divisible by 3')
elif num % 5 == 0:
    print(f'{num} is divisible by 5')
else:
    print(f'{num} is not valid')