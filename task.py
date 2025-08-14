number = "07041456383"	# User phone number
balance = 1000.0	# User balance
data_balance = 100	# User data balance
airtime_balance = 50	# User airtime balance
# Data top up variable
one_gig = 500
two_gig = 800
three_gig = 1000
# Borrowed airtime variable
hundred = 100
two_hundred = 200
# USSD variable
ussd = input("Enter USSD: ")
if ussd == "*555#":
    while True:
        command = int(input('''
        1. Buy airtime
        2. Buy data
        3. Borrow
        4. Check balance 
        5. Stop
        '''))
        if command == 1:
            self_or_others = int(input('''
            1. Buy for self
            2. Buy for others
            '''))
            if self_or_others == 1:
                amount = float(input("enter amount: "))
                if balance >= amount and amount >= 50:
                    balance -= amount
                    airtime_balance += amount
                    print(f"You have successfully bought {amount} NGN. worth of airtime for {number} and now have {balance} left while your airtime balance is {airtime_balance}")
                elif balance >= amount and amount < 50:
                    print("You can only top up airtime from 50 NGN. and above")
                else:
                    print("insufficient funds")
            elif self_or_others == 2:
                receiver_number = input("enter recipient number: ")
                amount = float(input("enter amount: ")) 
                if balance >= amount and amount >= 50:
                    balance -= amount
                    print(f"You have successfully bought {amount} NGN. worth of airtime for {receiver_number} and now have {balance} left")
                else:
                    print("insufficient funds")
            else:
                print("invalid command")
        elif command == 2:
            self_or_others = int(input('''
            1. Buy for self
            2. Buy for others
            '''))
            if self_or_others == 1:
                data = float(input('''
                1. 1gb = 500 NGN.
                2. 2gb = 800 NGN.
                3. 3gb = 1000 NGN.
                '''))
                if data >= 1 and data <= 3:
                    if data == 1 and balance >= one_gig:
                        balance -= one_gig
                        data_balance += one_gig
                        print(f"You have successfully bought 1gb @ {one_gig} NGN. for {number}, your balance is {balance} and your data balance is {data_balance}MB")
                    elif data == 2 and balance >= two_gig:
                        balance -= two_gig
                        data_balance += two_gig
                        print(f"You have successfully bought 2gb @ {two_gig} NGN. for {number}, your balance is {balance} and your data balance is {data_balance}MB")
                    elif data == 3 and balance >= three_gig:
                        balance -= three_gig
                        data_balance += three_gig
                        print(f"You have successfully bought 3gb @ {three_gig} NGN. for {number}, your balance is {balance} and your data balance is {data_balance}MB")
                    else:
                        print("insufficient funds")
                else:
                    print("invalid command")
            elif self_or_others == 2:
                receiver_number = input("enter number: ")
                data = float(input('''
                1. 1gb = 500 NGN.
                2. 2gb = 800 NGN.
                3. 3gb = 1000 NGN.
                '''))
                if data >= 1 and data <= 3:
                    if data == 1 and balance >= one_gig:
                        balance -= one_gig
                        print(f"You have successfully bought 1gb @ {one_gig} NGN. for {receiver_number}, your balance is {balance}")
                    elif data == 2 and balance >= two_gig:
                        balance -= two_gig
                        print(f"You have successfully bought 2gb @ {two_gig} NGN. for {receiver_number}, your balance is {balance}")
                    elif data == 3 and balance >= three_gig:
                        balance -= three_gig
                        print(f"You have successfully bought 3gb @ {three_gig} NGN. for {receiver_number}, your balance is {balance}")
                    else:
                        print("insufficient funds")
            else:
                print("invalid command")
        elif command == 3:
            borrow = int(input("enter 1 to borrow airtime or 2 to borrow data: "))
            if borrow == 1:
                amount = float(input('''
                1. 100 @125 NGN. 
                2. 200 @230 NGN.
                '''))
                if amount == 1:
                    airtime_balance += hundred
                    print(f"You have borrowed {hundred} NGN. worth of airtime to pay back 125 NGN. your airtime_balance is {airtime_balance}")
                elif amount == 2:
                    airtime_balance += two_hundred
                    print(f"You have borrowed {two_hundred} NGN. worth of airtime for {number} to pay back 230 NGN. your airtime balance is {airtime_balance}")
                else:
                    print("invalid command")
            elif borrow == 2:
                data = int(input('''
                1. 1gb = 500 NGN
                2. 2gb = 800 NGN
                3. 3gb = 1000 NGN.
                '''))
                if data == 1:
                    data_balance += one_gig
                    print(f"You have borrow {one_gig} worth of data for {number} and your data balance is {data_balance}MB")
                elif data == 2:
                    data_balance += two_gig
                    print(f"You have borrow {two_gig} worth of data for {number} and your data balance is {data_balance}MB")
                elif data == 3:
                    data_balance += three_gig
                    print(f"You have borrow {three_gig} worth of data for {number} and your data balance is {data_balance}MB")
                else:
                    print("invalid command")
            else:
                print("invalid command")
        
        elif command == 4:
            bal = int(input("enter 1 for airtime balance or 2 for data balance: "))
            if bal == 1:
                print(f"Your airtime balance is {airtime_balance}")
            elif bal == 2:
                print(f"Your data balance is {data_balance}MB")
            else:
                print("invalid command")
        elif command == 5:
            break
        else:
            print("invalid command")
                
                
else:
    print("invalid command")
