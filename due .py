while True:
    bill = float(input("Enter bill amount: "))
    paid = float(input("Enter amount paid: "))

    if bill == 0:
        break
    if paid < 0:
        continue
    if paid == bill:
        pass

    due = bill - paid
    print("Due amount is:", due)