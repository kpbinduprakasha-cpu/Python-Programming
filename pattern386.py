a=input()
for i in a:
    if i==" ":
        row=" "
    else:
        value=(ord(i)+1)
        row=chr(value)
    print(row,end="")
print()