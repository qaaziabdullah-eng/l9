n1=int(input("enter the first number: "))
n2=int(input("enter the seconde number: "))

while(n2!=0):
    t=n2
    n2=n1%n2
    n1=t

hcf=n1
print("hcf of the two number is: ",hcf)
