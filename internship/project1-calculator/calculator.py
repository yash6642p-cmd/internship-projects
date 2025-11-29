while True:
    print(""" 
    1. addition
    2. substraction
    3. multiplication
    4. exit
    """)
    choice = input("enter your choice")
    if choice == "4":
        break
    num1 = int(input("enter the number1"))
    num2 = int(input("enter the number2"))
    if choice == "1":
        print("addition is :",num1 +num2)
    elif choice == "2":
        print("substraction is :",num1 - num2)
    elif choice == "3":
        print("multiplication is :",num1 * num2)
    else :
        print("invalid")
        
    