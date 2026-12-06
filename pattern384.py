s=input()
m=int(input())
n=int(input())
for i in s:
    value=ord(i)
    if m <= value <= n:
        print(chr(value),end=" ")
print()