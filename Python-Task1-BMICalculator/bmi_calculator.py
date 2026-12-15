try:
    weight=float(input("Enter your weight in kg : "))
    height=float(input("Enter your height in cm : "))
    height=height/100
    if weight<=0 or height <=0:
       print("Weight and Height must be positive.")
    else:
       bmi=weight/(height*height)
       print("Your BMI is : ",round(bmi,2))
       if bmi<18.5:
          print("Underweight")
       elif bmi<25:
          print("Normal weight")
       elif bmi<30:
          print("Overweight")
       else:
          print("Obese")
except ValueError:
    print("Please enter valid number!")
except ZeroDivisionError:
   print('Height can not be Zero!')
   
