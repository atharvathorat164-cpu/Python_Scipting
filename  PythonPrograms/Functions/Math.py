def Add(a,b):
    print("Sum is : ",a+b)

def Sub(a,b):
    print("Sub is : ",a-b)

def Mul(a,b):
    print("Mul is : ",a*b)

def Mod(a,b):
    print("Mod is : ",a%b)

n1, n2=input("Enter a number : ").split(" ")
a=int(n1)
b=int(n2)
Add(a,b)
Sub(a,b)
Mul(a,b)
Mod(a,b)
