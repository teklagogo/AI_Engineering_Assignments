weight = float(input("შეიყვანეთ წონა (კგ): "))
height = float(input("შეიყვანეთ სიმაღლე (მ): "))

if height <= 0:
    print("სიმაღლე უნდა იყოს 0-ზე მეტი!")
else:
    bmi = weight / (height ** 2)
    print("თქვენი BMI არის:", bmi)

    if bmi < 19:
        print("underweight")
    elif bmi <= 25:
        print("normalweight")
    else:
        print("overweight")
