 balance = 5000
pin = 1223
count = 0
while True:
    user_pin = int(input("enter the pin"))
    if user_pin == pin:
        amount = int(input("enter the amount"))
        if amount <= balance:
             balance -=amount
             print("your amount is withdrawal")
             print("remaining balance",balance)
        else:
            print("insufficient balance")
    else:
        count+=1
        print("incorrect pin")
        if count == 3:
            print("your card is blocked")
            break
             
