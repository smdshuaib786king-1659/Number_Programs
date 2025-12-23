num=5
count=0
val=1
while val!=6:
    if num%val==0:
        count+=1
        val+=1
if count==2:
    print(f'{num}is prime number')
else:
    print(f'{num}is not prime number')
