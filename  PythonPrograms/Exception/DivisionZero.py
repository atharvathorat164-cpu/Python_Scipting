n1, n2 =map(int,input("Enter two number : ").split())
try:
    result=n1/n2
except ZeroDivisionError:
    print("Second Num Cannot be Zero")
else : 
    print(result)
finally:
    print("Programmed Finished")