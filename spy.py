num=123
sum=0
product=1
while num!=0:
    rem=num%10
    sum=sum+rem
    product=product*rem
    num//=10
if sum==product:
    print("spy number")
else:
    print("not spy number")
    
