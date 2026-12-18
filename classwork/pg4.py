n=int(input("Enter a number: "))
ones=0
temp=n
while temp>0:
    ones+=1
    temp>>=1
return ones