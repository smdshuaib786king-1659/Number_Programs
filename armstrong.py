num=153
temp=num
sum_n=0
power=len(str(num))
while num!=0:
    rem=num%10
    sum_n=sum_n+rem**power
    num//=10
if sum_n==temp:
    print("it is armstrong number")
else:
    print("it is not a armstrong number")
