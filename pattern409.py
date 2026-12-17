t=input()

value=float(t[:-1])
unit=t[-1]

if unit=="C":
    c=value
    f=c*9/5+32
    k=c+273
    
elif unit=="F":
    f=value
    c=(f-32)*5/9
    k=c+273
    
elif unit=="K":
    k=value
    c=k-273
    f=c*9/5+32
    
print(str(round(c,2))+"C")
print(str(round(f,2))+"F")
print(str(round(k,2))+"K")