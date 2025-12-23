first=0
second=1
pos=6
if pos>0:
    if pos==1 or pos==2:
        print(pos-1)
    else:
        for op in range(pos-2):
            sum=first+second
            first=second
            second=sum
        print(sum)

else:
    print("not possible")