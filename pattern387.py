a=input()
world=""
result=""
for i in a:
    if i==" ":
        result+=world+" "
        world=""
        continue
    if world=="":
        ch=chr(ord(i)+1)
        world+=ch
        continue
    world+=i
result+=world
print(result)