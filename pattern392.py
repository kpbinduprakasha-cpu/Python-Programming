a=float(input())
b=int(input())
count=0
for i in range(1,b+1):
    count+=a**i
print(round(count,4))