a=input()
least_chr=a[0]
max_char=a[0]
for i in a:
    if ord(i)<ord(least_chr):
        least_chr=i
    if ord(i)>ord(max_char):
        max_char=i
print(least_chr,max_char)