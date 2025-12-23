num=121
rev=0
while num!=0:
    rem=num%10
    rev=rev*10+rem
    num//=10
if num==rev:
    print("palindrome")
else:
    print("not plaindrome")

