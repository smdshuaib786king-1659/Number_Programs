num=6
sum=0
for val in range(1,num//2+1):
    if num%val==0:
        sum=sum+val
if sum==num:
    print("perfect number")
else:
    print("not perfect number")
