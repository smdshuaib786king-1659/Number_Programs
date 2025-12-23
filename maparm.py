def arm(num,sum=0):
    power=len(str(num))
    temp=num
    while num!=0:
        rem=num%10
        sum=sum+rem*power
        num//=10
    if temp==sum:
        return "armstrong"
    return "notarmstrong"
num=153
print(list(map(arm,range(100,153))))
