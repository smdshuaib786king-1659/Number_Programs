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
def EMIRP(num):
    res=reverse(num)
    if prime(num) and res!=num and prime(res):
        return "EMIRP NUMBER"
    return "not EMIRP NUMBER"
num=13
print(EMIRP(num))
