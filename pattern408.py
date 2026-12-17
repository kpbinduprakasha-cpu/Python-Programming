a=int(input())
for i in range(a):
    left_space=" "*(a-i-1)
    ch=chr(65+i)
    
    if i==0:
        part=ch
    else:
        part=ch+" "*(2*i-1)+ch
    middel_space=" "*(2*(a-i)-1)
    print(left_space+part+middel_space+part)