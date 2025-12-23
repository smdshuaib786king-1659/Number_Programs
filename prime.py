num=11
count=0
for val in range(1,num+1):
    if num%val==0:
        count+=1
        print(val)
if count==2:
    print("it is prime")
else:
    print("it is not prime")
