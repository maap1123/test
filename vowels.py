a=str(input("enter a char:"))
b="aeiou"
count=0
for i in a:
    if i in b:
        count+=1
print('count of vowels =',count)