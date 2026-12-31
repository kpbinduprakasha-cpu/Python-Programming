num_list = [1, 6, 32, 93, 71, -20, 30, -90, 50]
n=int(input())
value=[]
for i in range(len(num_list)):
    count=num_list[i]
    if n<count:
        value+=[count]
print(value)