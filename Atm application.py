#ATM Application
account=100000
card=input("Insert the card:")
pwd=int(input("enter the password:"))
'''while True:
    if card=='c':
        print("welcome Pooja")
    else:
        print("invalid card")
    if pwd==1234:
        print("1234")
    else:
        print("incorrect password")
    options=int(input("choose option 1.balance_enquire 2.withdrawl"))
    if options==1:
        print("your account balance is:100000")
    elif options==2:    
        amount=int(input())
        remain=account-amount
        print("the remain account balance is:",remain)
        break
    else:
       print("invalid option")'''

#ATM APPLICATION

while True:
    account=100000
    pwd=1234
    card=input("insert the card")
    if card=="c":
        print("welcome pooja")
        password=int(input("enter password:"))
        if password==pwd:
            option=int(input('''choose the option
                                         1.balance enq
                                         2.withdraw'''))
            if option==1:
                print("your acc balance is:",account)
            elif option==2:
                money=int(input("enter the amount"))
                print(money)
                balance=account-money
                print("rem acc bal is ",balance)
            else:
                print("invalid option")
        else:
            print("incorrect password")
    else:
        print("invalid card")
        
