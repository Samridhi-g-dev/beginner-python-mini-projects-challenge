# function created to detect a palindrome
def pal(num):
    x1 = num[::-1]
    # it means reverse of that string
    if x1 == num:
        x = 'palindrome'
    else:
        x = 'not a palindrome'
    print(x)
    return(x)


ans = input('word: ')
jim = pal(ans)
if jim == 'palindrome':
    print('yay!')
else:
    print('uh oh')