num=12
if num>1:
    for val in range(2,int(num**0.5)+1):
        if num%val==0:
            print('not prime')
            break
    else:
        print("prime")
else:
    print("not prime")