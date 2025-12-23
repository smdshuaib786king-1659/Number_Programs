def fact(num,fact=1):
    for val in range(1,num+1):
        fact=fact*val
    return fact
def add_fact(num,sum=0):
    while num!=0:
        rem=num%10
        sum=sum+fact(rem)
        num//=10
    return sum
def strong(num):
    if num==add_fact(num):
        return "strong number"
    return "not strong number"
num=145
print(strong(num))
