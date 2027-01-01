a=int(input())
value=[]
first=[]
second=[]
for i in range(a):
    b=int(input())
    value+=[b]
print(value[:2]+value[-2:])