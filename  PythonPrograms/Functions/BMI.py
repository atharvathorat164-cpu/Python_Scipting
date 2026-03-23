weight=float(input("Enter Body weight in kg  : "))
height=float(input("Enter Hightin cm : "))
bmi=weight/(height*height)
print("Body Mass Index : ",bmi)
if(bmi<=18):
    print("BMI is Low < 18")
elif(bmi>18 and bmi<=24):
    print("BMI is Normal > 18 ,24")
elif(bmi>24 and bmi<30):
    print("BMI is Overweight bet 24 and 30")
else:
    print("Obese")
