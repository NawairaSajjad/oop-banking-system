class Bank:
    
    balance = 0
    
    def __init__(self,userName,accountNumber,DOB,motherName):
        self.userName = userName
        self.accountNumber = accountNumber
        self.DOB = DOB
        self.motherName = motherName
        print(self.userName,self.accountNumber,self.DOB,self.motherName)

    def debit(self,amount):
        if( self.balance >= amount):
            self.balance -= amount
            print('')
        else:
            print("Unsufficient balance !!")

    def credit(self,amount):
        self.balance += amount
        
    def balanceInAccount(self):
        print('\nCurrent balance',self.balance)
        
        
print("\t\tWelcome to ABC bank")
accountHolder = input("enter your name : ")
accNum = int(input("enter your 14 digit account number : "))
dateOfBirth = input("enter your date of birth : ")
motherName = input("enter your mother name : ")

object = Bank(accountHolder,accNum,dateOfBirth,motherName)

print("Hello,",accountHolder)
while True:
    choice = int(input("What would you like to do ? \n 1:  Credit (Deposit Money) \n 2: Debit (Withdraw Money) \n 3: Check Balance \n 4: Exit \n  Enter your choice :"))
    if choice == 1:
     depositAmout = int( input("\nenter amount :"))
     object.credit(depositAmout)
     print('\n',depositAmout,"has deposited successfully!\n")
    elif choice == 2: 
     withdrawAmout = int(input("\nenter amount :"))
     object.debit(withdrawAmout)
     print('\n', withdrawAmout, "has been withdrawn successfully!\n")
    elif choice == 3:
     object.balanceInAccount()
    elif choice == 4 :
        print("thanks for visiting our bank.")
        break
    else:
        print("Invalid choice, please try again.")