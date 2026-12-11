a=int(input())
alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i in range(1,a+1):
    for j in range(a-i):
        print(" ",end=" ")
    for j in range(0,i):
        print(alphabet[j],end=" ")

    print()