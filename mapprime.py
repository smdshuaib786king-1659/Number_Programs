def prime(num,count=0):
    for val in range(1,num+1):
        if num%val==0:
            count+=1

    if count==2:
        return "prime"
    return "not prime"
num=5
print(list(map(prime,range(5,15))))
