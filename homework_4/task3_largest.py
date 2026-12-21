a = float(input("შეიყვანეთ პირველი რიცხვი: "))
b = float(input("შეიყვანეთ მეორე რიცხვი: "))
c = float(input("შეიყვანეთ მესამე რიცხვი: "))

if a == b or a == c or b == c:
    print("შეიყვანეთ განსხვავებული რიცხვები!")
else:
    if a > b and a > c:
        biggest = a
    elif b > a and b > c:
        biggest = b
    else:
        biggest = c
    print("ყველაზე დიდი რიცხვია:", biggest)
