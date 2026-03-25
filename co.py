n=1234
c=0
while n>0:
    c=c+1
    n=n//10
print(c)    
u=1234
sum=0
while u>0:
    d=u%10
    sum=sum+d
    u=u//10
print(sum) 
z=121
temp=z
r=0
while z>0:

    d= z%10
    r=r*10+d
    z=z//10
if temp==r:
    print("palindrome") 
else:
    print("not palindrome")      