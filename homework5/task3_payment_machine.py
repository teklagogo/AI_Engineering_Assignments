remaining = 50
print(f"გადასახდელი თანხა: {remaining} ლარი")

while remaining > 0:
    bill = input("მოათავსეთ კუპიურა (5, 10, 20): ")

    if bill not in ["5", "10", "20"]:
        print("გთხოვთ, შეიტანოთ ვალიდური კუპიურა")
        continue

    remaining -= int(bill)

    if remaining > 0:
        print(f"დარჩენილი გადასახდელი თანხა: {remaining} ლარი")

print("გადასახადი გადახდილია")
print(f"თქვენი ხურდაა: {-remaining} ლარი")
