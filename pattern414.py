a=input()
b=input()
space=""
for i in a:
    if i in b:
        space+=i
if b==space:
    print("Yes")
else:
    print("No")