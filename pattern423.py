L = [1, 20, 33, 45, 520, 64, 71, 852, 9999, 101010]

a=int(input())
b=int(input())
length=len(L)
array=[]
for i in range(length):
    if i==a:
        array+=[b]
    else:
        array+=[L[i]]
print(array)
        