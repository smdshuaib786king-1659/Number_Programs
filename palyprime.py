def prime(num,count=0):
    for val in range(1,num+1):
        if num%val==0:
            count+=1
    return count==2
def reverse(num,rev=0):
    while num!=0:
        rem=num%10
        rev=rev*10+rem
        num//=10
    return rev
def palyprime(num):
    if prime(num) and reverse(num)==num:
        return "palyprime"
    return "not palyprime"
num=11
print(palyprime(num))

