#a="Hellow world by atharva"
#b=str("Hellow world by atharva")

a=[1,2,3]
b=[1,2,3]
if a is b:#is compare memory address
    print("Using is True")
else:
    print("Using is False")

if a==b:#compare contain
    print("Using == True")
else:
    print("Using == False")