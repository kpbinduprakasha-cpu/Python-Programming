n=int(input())
a=65
for i in range(n):
    print(" "*(n-i-1),end="")
    print(chr(a),end="")
    a+=1
    
    if i>0:
        print(" "*(2*i-1),end="")
        print(chr(a),end="")
        a+=1
    print()
a=65+(2*n-5)

for i in range(n-2,-1,-1):
    print(" "*(n-i-1),end="")
    
    if i>0:
        print(chr(a),end="")
        print(" "*(2*i-1),end="")
        print(chr(a+1),end="")
        a-=2
    else:
        print("A",end="")
    print()