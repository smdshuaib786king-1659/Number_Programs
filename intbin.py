num=14
place=1
bin=0
while num!=0:
    rem=num%2
    bin=bin+rem*place
    place=place*10
    num//=2
print(bin)
