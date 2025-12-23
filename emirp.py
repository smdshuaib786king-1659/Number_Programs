def prime(numm,val):
    if val==num+1:
        return 0
    if num%val==0:
        return 1+prime(num,val)
    return 0+prime(num,val)

def reverse(num,place):
    if num==0:
        return 0
    return(num%10)*place+reverse(num//10,place//10)
def emirp(num):
    res=reverse(num,place)

    if prime(num,val)==2 and res!=num and prime(res,val)==2:
        return"emirp number"
    return "Not emirp number"
num=17
val=1
place=10**(len(str(num))-1)
emirp(num)
