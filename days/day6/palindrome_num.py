n = int(input("enter your number : "))

orgno = n
rev = 0

while n > 0:
    ld = n % 10 # last digit => 123 % 10 = 3
    rev = (rev * 10) + ld # rev = rev * 10 + ld => rev = 0 * 10 + 3 => rev = 3
    n = n // 10  # n = n // 10 or n = n / 10 => 123 // 10 = 12.3 => 12

if orgno == rev:
    print(f'{orgno} is a palindrome number i.e {rev}')

else:
    print(f'{orgno} is not a palindrome number')