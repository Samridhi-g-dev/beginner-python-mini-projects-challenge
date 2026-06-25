#Armstrong Number Code - Check if a number is indeed an Armstrong Num

num = int(input('Enter a number: '))
s = 0
temp = num

while temp > 0:
    r = temp % 10
    s += r**3
    temp //= 10

if num == s:
    print('It is an Armstrong number')
else:
    print('It is not an Armstrong number')

# This r = temp % 10 returns the last digit of the number in each iteration.
# As it returns the remainder when the number is divided by ten.
# This temp //= 10 removes the last digit of the original number in each iteration via floor division.
# This divides each number by ten which results in a decimal answer, and it rounds that result to an integer before it.
# E.g. - 236 will become 23.6 which will be rounded to 23 (Hence removing the last digit in each iteration).
# This repeats so that every digit of the original number is cubed then added to the sum to
# compare the sum to the original number.