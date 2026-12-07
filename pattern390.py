a=int(input())
b=int(input())
value=0
count=0
for i in range(a,b+1):
    value+=1
    count+=i
print(count)
print((count/value))