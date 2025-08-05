a=str(input('enter a palindrome:'))
pal=a[::-1]
if pal==a:
    print("its a palindrome")
else:
    print("its not a palindrome")