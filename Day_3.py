# print("Hi Welcome to the rollercoaster!")
# height = int(input("What is your height in cm? "))
# if height >120:
#  print("Yes enter the ride")
# else:
#   print("can't enter the ride ")
# code for bmi input from user and reversion if else
weight=float(input("enter your weight in kgs"))
height=float(input("enter your height in meters"))
# bmi= round(weight/(height**2),2)
bmi = round(weight / (height ** 2), 2)
print(f"your bmi is {bmi}")
if bmi <25:
    print("you are normal weight")
elif bmi >=25:
    print("you are overweight")
else:
    print("you are of underweight")