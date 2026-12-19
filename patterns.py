n=int(input("enter the number : " ))
for i in range(1,n+1):
    for j in range (1,i+1):
        print("*",end= " " )
    print()
n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=' ')
    print()
n=5
for i in range(1,n+1):
    for s in range(n-1):
        print(' ',end=" ")
    for j in range(i):
        print("*",end=" ")
    print()
n=5 
for i in range(1,n+1):
    for s in range(n-1):
        print(" ",end=" ")
    for j in range(2*i-1):
        print("*",end=" ")
    print()