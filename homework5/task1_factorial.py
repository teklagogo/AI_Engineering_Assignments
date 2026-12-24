n = int(input("შეიყვანეთ რიცხვი: "))

if n < 0:
    print("უარყოფითი რიცხვის ფაქტორიალი არ არსებობს")
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    print(f"{n}-ის ფაქტორიალი არის {factorial}")
