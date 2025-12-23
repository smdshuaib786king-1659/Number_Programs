num=135
temp=num
sum=0
power=len(str(num))
while num!=0:
    rem=num%10
    sum=sum+rem**power
    power=power-1
    num//=10
if sum==temp:
    print("disaram number")
else:
    print("not disarm number")
