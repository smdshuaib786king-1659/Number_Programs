num=1110
intt=0
place=0
while num!=0:
    rem=num%10
    intt=intt+rem*(2**place)
    place=place+1
    num//=10
print(intt)
    
