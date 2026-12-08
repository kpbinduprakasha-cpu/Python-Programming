a=int(input())
for i in range(a):
     star="* "*(a-i)
     space="  "*(2*i)
     print(star+space+star)
    
    
for i in range(a):
    star="* "*(i+1)
    space="  "*(2*(a-i-1))
    print(star+space+star)