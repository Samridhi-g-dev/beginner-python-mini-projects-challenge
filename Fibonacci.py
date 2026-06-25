#FIBBONACCI SEQUENCE CODE!
a = int(input('Enter the first number - '))
b = int(input('Enter the second number - '))
n = int(input('Enter the number of elements in the sequence - '))

print(a, b, end=" ")
while n-2:
    c = a+b
    a = b
    b = c
    print(c, end=" ")
    n = n-1

# The end=" " parameter in the print function specifies what should be printed at the end of the output,
# instead of the default newline character (\n).
# By setting end=" ", the code ensures that each number in the sequence is printed on the same line,
# separated by a space.

