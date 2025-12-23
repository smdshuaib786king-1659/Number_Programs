def add(num,res=0):
    while num!=0:
        rem=num%10
        res=res+rem
        num//=10
    return res
l=[1,2,3,4,5]
print(tuple(map(add,l)))
