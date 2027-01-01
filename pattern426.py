L = [1, "two", 9, 5.09, "Three", -558, "four", -93.7, "six"]

a=int(input())
b=int(input())
value=L[a]
value2=L[b]
L[a]=value2
L[b]=value
print(L)