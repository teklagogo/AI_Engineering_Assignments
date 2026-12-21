a = float(input("შეიყვანეთ პირველი რიცხვი: "))
b = float(input("შეიყვანეთ მეორე რიცხვი: "))
op = input("შეიყვანეთ ოპერატორი (+, -, *, /): ")

if op == "+":
    print("შედეგი:", a + b)
elif op == "-":
    print("შედეგი:", a - b)
elif op == "*":
    print("შედეგი:", a * b)
elif op == "/":
    if b == 0:
        print("0-ზე გაყოფა შეუძლებელია!")
    else:
        print("შედეგი:", a / b)
else:
    print("უცნობი ოპერატორი!")
