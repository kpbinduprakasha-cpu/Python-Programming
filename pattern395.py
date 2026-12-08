a=int(input())

for i in range(a):
    print(" "*(a-i-1)+chr(65+i),end="")
    if i>=1:
        print(" "*(2*i-1)+chr(65+i),end="")
    print()
    
for i in range(a-2,-1,-1):
    print(" "*(a-i-1)+chr(65+i),end="")
    if i>=1:
        print(" "*(2*i-1)+chr(65+i),end="")
    print()