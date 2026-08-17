BORDER_COUNT = 25

STAR_BORDER = "*" * BORDER_COUNT
DASH_BORDER = "-" * BORDER_COUNT
#this are the variables for the asterisk lines and the border lines


 

print("\n" + STAR_BORDER + "\nWelcome to Banco Popular!\n" + STAR_BORDER)
#this prints "welcome to Banco Popular" before I even put a number

print("\n" + DASH_BORDER + "\nAccount Setup\n" + DASH_BORDER + "\n")
#This prints "Account setup" just as it printed "welcome to Banco Popular" with the lines making it look pretty 

name = input("Account name: ")
#Asks the users "Account name"


amount = 0 
balance = 0
Amount = 0 
NewBalance = 0 
AmountWithdraw = 0 
penalties = 0 
deposit_counter = 0 
withdrawal_counter = 0
penalties_counter = 0 
initial_balance = 0
porcentage = 0 

#all the variables where put outside the loop so that they could save 

while True: 
    try: 
    
            
            
        balance = (input("Starting balance: $")) #Asking what's the starting balance for the user
        float_convertor = float(balance) #CONVERTS BALANCE TO FLOAT 
        initial_balance = balance #CREATES NEW VARIABLE SO THAT BALANCE IS NOT CHANGED 

        change = False #varaible to help the user get out of the loop depending on the input 
        The_value = float_convertor > 0 # chec
        format_balance = f"{float_convertor:.2f}"

        rounding = (balance == format_balance) or ("0" + balance == format_balance)

        if The_value and rounding:
            change =True
        else:
                
            integer = int(balance) == float_convertor
            if The_value and integer:
                change = True 

        if change:
                starting_balance_for_invalid_inputs = float_convertor
                balance = starting_balance_for_invalid_inputs
                change = True
                break     

    except ValueError: #IF VALUE ERROR HAPPENS THE PROGRAM WILL CONTINUE 
        continue

       
balance = float(balance)    # CONVERTS BALANCE TO FLOAT  
initial_balance = float(initial_balance)    # CONVERTS INITIAL BALANCE TO FLOAT 
print(
"\nWelcome new account member!\n"
f"Account {name} created with starting balance: ${balance:.2f}"
)#PRINTS A WELCOME MESSAGE TO THE NEW ACCOUNT MEMBER  



while True: #CREATES A LOOP 

#If the user puts an "str" instead of an "int" the program will expect the value and it will print invalid option 
    if balance < 0: # IF BALANCE IS BELOW ZERO IT WILL PRINT ONLY THREE CHOICES, THIS IS THE MENU OF THE "BANK"
        choice = (input(
        "\nSelect option:\n"
        "(1) Deposit funds\n"
        "(2) Withdraw funds\n"
        "(3) View bank account balance\n"
        ))
        if choice != "1" and choice != "2" and choice != "3": #IF NONE OF THE CHOICES ARE SELECTED IT WILL SEND THE USER BACK TO THE MENU 
            print(end = "")
            
        

    elif balance >= 0: # IF THE BALANCE HAS MORE THAN ZERO DOLARS IN THE ACCOUNT IT WILL PRINT THE FOUR OPTIONS SO THAT THE USER CAN EXIT 
        choice = (input(
            "\nSelect option:\n"
            "(1) Deposit funds\n"
            "(2) Withdraw funds\n"
            "(3) View bank account balance\n"
            "(4) Close account\n"
        ))
        if choice != "1" and choice != "2" and choice != "3" and choice != "4": # if the choice is not 1,2,3,4 then it will go back to the loop 
                print(end = "") 
        porcentage = (((balance - initial_balance) / initial_balance) * 100) #FORMULA TO GET THE PERCENTAGE OF THE final balance 
                
        if choice == "4": #SELECTING CHOICE FOUR WILL EXECUTE THE FOLLOWING  
            print(STAR_BORDER + "\nClosing Account\n" + STAR_BORDER) #prints clossing account in a formal way 
            
            print("\n")
            print (DASH_BORDER + "\nFinal Account Statement\n" + DASH_BORDER) #prints account statement in a formal way 
            print(f"\nAccount name: {name}\n" #prints account name 
                f"Initial balance: ${initial_balance:.2f}\n" #prints initial balance 
                f"Final balance: ${balance:.2f} ", end= "" #prints final balance 
            )
            if porcentage < 0:
                print(f"({porcentage:.2f}%)")#prints the positive porcentage  

            else: 
                 print(f"(+{porcentage:.2f}%)") #prints the positive porcetage 
                
                
            print(f"Deposit count: {deposit_counter}\n" #rprints the numbers of times that the user entered the deposit option 
                f"Withdrawal count: {withdrawal_counter}\n" #shows the times that the user used the withdrawal option
                f"Overdraft penalty count: {penalties_counter}" #shows the times of penalties that where applied 
                )
            break   
    

        
#asks what does the user want's to do with the account giving him or her 4 options that will execude one time every time he starts the program again. 

    if choice == "1": #the first option will deposit the amount the user wishes for 



        print(f"{DASH_BORDER}\nDeposit Funds\n{DASH_BORDER}") #It will print two lines with the words "deposit funds" in the middle making it look better 
        try:
            Amount = (input("Amount to deposit: $")) #Asks the user for the desired amount that he/she want's to deposit 
            amount_to_deposit = float(Amount) #converts the amount that was received as a string to a float so that we can deal with it 

            change = False # variable that tells the program when to continue and when not 
            positive_value = amount_to_deposit > 0 #if the amount is larger than zero 
            format_deposit = f"{amount_to_deposit:.2f}"  #converts the amount to two points decimals 

            ROUND = (Amount == format_deposit) or ("0" + Amount == format_deposit) #compares

            if positive_value and ROUND: #if the two values are positive and what the user put was two point decimals 
                change = True

            else: 
                integer = int(Amount) == amount_to_deposit #if the two values are positive and it was an integer then it will continue 
                if positive_value and integer:
                    change = True

            if change:
                Amount = amount_to_deposit  #passes the values of the variable amount to the variable amount_to_deposit
                balance += Amount #sums to the balance 
                deposit_counter += 1 #sums to the counter 
                print(
                    f"Account Name: {name}\n" #prints the account name 
                    f"Deposit Amount: ${Amount:.2f}\n" #prints the deposit amount 
                    f"New Balance: ${balance:.2f}"#prints the new balance 
                    )
            else: 
                print("Transaction failed: Invalid deposit amount.") #prints an error message to the user and then sends them back to the menu 
                continue 

        except ValueError:
            print("Transaction failed: Invalid deposit amount.") #prints an error message to the user and then sends them back to the menu 
            continue

#The withdrawals start here 
    
    elif choice == "2":
        print(f"{DASH_BORDER}\nWithdraw Funds\n{DASH_BORDER}") #prints "withdraw funds" in a formal way 

        try:
            AmountWithdraw = input("Amount to withdraw: $") #prompts the user for the amount they want to withdraw 
            Float = float(AmountWithdraw) #converts the amount withdrawn into a float 

            a_way_out = False # variable that helps the user get out of the loop depending on what money they withdraw. 
            penalties = 0 
            comprobation = False #
            The_value = Float > 0 
            invalid_comp_with = f"{Float:.2f}"

            rounding = (AmountWithdraw == invalid_comp_with) or ("0" + AmountWithdraw == invalid_comp_with)

            if The_value and rounding:
                    comprobation = True

            else:
                real_number = int(AmountWithdraw) == Float
                if The_value and real_number:
                    comprobation = True

            if comprobation:
                AmountWithdraw = Float
                New_balance = balance - AmountWithdraw
                
                if New_balance >= -100:  #If the new balance is in between positives and -100 this logical condition will trigger 
                        penalties = 0 
                        a_way_out = True
                elif New_balance < -100 and New_balance > -1000:  #if the balance is in between -100 and -10000 it will print what's in the block below 
                        penalties = AmountWithdraw * 0.01 #multiplies the amount withdrawn with .01 so that it can then be added to the balance as a penalty 
                        penalties_counter += 1
                        a_way_out = True
                        print(f"Withdrawal amount is greater than account balance. Overdraft penalty of 1% applied.")

                elif New_balance <= -1000 and New_balance > -5000: #if the balance is in between -1000 and -5000 it will do whats in the block below 
                        penalties = AmountWithdraw * 0.03 #multiplies the amount withdrawn with .03 so that it can then be added to the balance as a penalty 
                        penalties_counter += 1
                        a_way_out = True
                        print(f"Withdrawal amount is greater than account balance. Overdraft penalty of 3% applied.") #prints an error message 

                elif New_balance <= -5000:
                        print("Transaction failed: withdrawal amount exceeds overdraft limit.") #prints an error message 

                if a_way_out:
                        balance = New_balance - round(penalties, 2) #passes the values of balance to the variable New balance and then substracts the penalties rounded to two point decimals 
                        withdrawal_counter += 1 #adds one to the withdrawal counter 
                        print( #prints the balance after withdrawal 
                            
                        f"Account Name: {name}\n" #prints the account name 
                        f"Withdrawal Amount: ${AmountWithdraw:.2f}\n" #prints the withdrawal amount 
                        f"penalties: ${penalties:.2f}\n" #Prints the penalties 
                        f"New Balance: ${balance:.2f}" #prints the new balance 
                    
                )
                        

                        LEFT_OVER_PENNIES = round(AmountWithdraw * 100) #converts the decimal to an integer 
                                
                            
                        print("Currency withdrawn:")
                        hundreds_dollars  = (LEFT_OVER_PENNIES // 10000)
                        if hundreds_dollars > 0:
                            print(f"$100s: {int(hundreds_dollars)}") #prints the hundreds of the amount withdrawn 

                        fifties_dollars  = (LEFT_OVER_PENNIES % 10000) // 5000
                        if fifties_dollars > 0:
                            print(f"$50s: {int(fifties_dollars)}") #prints the fifties of the amount withdrawn 

                        twenties_dollars  = (LEFT_OVER_PENNIES % 5000) // 2000
                        if twenties_dollars > 0:
                            print(f"$20s: {int(twenties_dollars)}")  #prints the twnenties of the amount withdrawn 

                        ten_dollars = (LEFT_OVER_PENNIES % 5000 % 2000) // 1000
                        if ten_dollars > 0:
                            print(f"$10s: {int(ten_dollars)}") #prints the 10's of the amount wihtdrawn 

                        five_dollars = (LEFT_OVER_PENNIES % 1000) // 500
                        if five_dollars > 0:
                            print(f"$5s: {int(five_dollars)}") #prints the 5's of the amount withdrawn 

                        dollars = (LEFT_OVER_PENNIES % 500) // 100 
                        if dollars > 0:
                            print(f"$1s: {int(dollars)}")  #prints the dollars of the amount withdrawn 

                        quarters = (LEFT_OVER_PENNIES % 100) // 25
                        if quarters > 0:
                            print(f"quarters: {int(quarters)}")  #prints the quarters of the amount withdrawn 

                        dimes = (LEFT_OVER_PENNIES % 25) // 10
                        if dimes > 0:
                            print(f"dimes: {int(dimes)}") #prints the dimes of the amount withdrawn 

                        nickels = (LEFT_OVER_PENNIES % 25 % 10) // 5
                        if nickels > 0:
                            print(f"nickels: {int(nickels)}") #prints the nickels of the amount withdrawn 

                        pennies = (LEFT_OVER_PENNIES % 25 % 10 % 5) // 1 
                        if pennies > 0:
                            print(f"pennies: {int(pennies)}")  # print the pennies of the amount withdrawn
            else: 
                 print("Transaction failed: Invalid withdrawal amount.")

        except ValueError:
            print("Transaction failed: Invalid withdrawal amount.") #prints a failed message and then sends the user back to the main menu 
            continue
    
    #the view balance account statts here:

    
    if choice == "3": #SELECTING THE THIRD CHOICE WILL EXECUTE THE FOLLOWING 
            print(f"{DASH_BORDER}\nAccount Balance\n{DASH_BORDER}\n" #PRINTS THE WORDS "ACCOUNT BALANCE" WITH BORDERLINES IN THE SIDES MAKING IT LOOK MORE FORMAL 
                
            f"Account Name: {name}\n" #SHOWS THE ACCOUNT NAME 

            f"Balance: ${balance:.2f}" #SHOWS THE BALANCE OF THE ACCOUNT 
            )
print("\nThank you for banking with Banco Popular!") #AFTER THE PROGRAM WAS EXECUTED WITH EASE IT WILL PRINT A THANK YOU MESSAGE TO THE USER. 