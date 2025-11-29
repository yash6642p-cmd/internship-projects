age = int(input("enter your age"))
ticket =input("enter 0 for True and 1 for False")
flag =(ticket=='0')
if age>=18:
    print("you are allowed")
    if flag == True:
        print("you can enter")
    else:
        print("you are allowed but you have not the ticket")
elif age <15:
    print("only allowed with parents")
else:
    print("not allowed")
    