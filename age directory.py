name = input("What is your name? ")
age = input("How old are you? ")
age = int(age)
if age <= 0:
    print("Invalid age, please enter a positive integer")
elif age >= 18:
    print("Hello", name,",You ARE eligible to for a driving a driver's license")
else:
    print("Hello", name,",Yoa are NOT eligible for a driving license")
