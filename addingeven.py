num=9618191968
res=0
while num!=0:
    rem=num%10
    if num%2==0:
        res=res+rem
    num=num//10
print(res)
