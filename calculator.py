a=int(input("Cost of 1st item : "))
b=int(input("Cost of 2nd item : "))
c=int(input("Cost of 3rd item : "))
sum=a+b+c
if sum>50:
    total_cost=sum-(0.1*sum)
    print(total_cost)
else:
    print(sum)    