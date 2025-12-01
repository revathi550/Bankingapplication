import random
class Bank:
    Holder_Details=[]
    def create_new_Account(self):
        print('***===*** Welcome to Union Bank ***===***')
        new_Holder={}
        new_Holder['Holder_Name']=input("Enter Holder name:")
        new_Holder['Aadhar_Number']=input("Enter Aadhar number:")
        new_Holder['Mobile']=input("Enter Mobile number:")
        new_Holder['IFSCCODE']='IFSC05235'
        data=random.randint(1111111111,9999999999)
        new_Holder['Account_Number']=data
        Type_of_ACC=input("Select Account Type Saving/ Zero:").lower()
        while True:
            if Type_of_ACC =='saving':
                print('Your Account is saving you have to deposite 500 rupees:')
                s_acc=int(input('Deposite 500 rupees:'))
                if s_acc==500:
                    new_Holder['Sufficient_Balance']=s_acc
                    break
                else:
                    print("=== please Deposite 500 rupees then only your Account created! ===")
            if Type_of_ACC=='zero':
                print("Your Account is Zero You have to deposite 100 rupees:")
                s_acc=int(input("Deposite 100 rupees:"))
                if s_acc==100:
                    new_Holder['Sufficient_Balance']=s_acc
                    break
                else:
                    print("please Deposite 100 rupees then only Your Account Created!***")
        Bank.Holder_Details.append(new_Holder)
        print(Bank.Holder_Details)
    def Deposit(self):
        print("=====Welcome to deposite Option =====")
        n1=input('Enter Holder name:')
        n2=int(input('Enter Account Number:'))
        n3=int(input('Enter Deposite money:'))
        for x in Bank.Holder_Details:
            if x['Holder_Name']==n1 and x['Account_Number']==n2:
                data1=x.get("Sufficient_Balance")
                x["Sufficient_Balance"]=data1+n3
        print(Bank.Holder_Details)
    def with_Draw(self):
        print("=====Welcome to withdraw option =====")
        p1=input("Enter Holder Name: ")
        p2=int(input("Enter Account Number: "))
        p3=int(input('Enter amount to withdraw: '))
        for x in Bank.Holder_Details:
            if x['Holder_Name'] == p1 and x['Account_Number']==p2:
                if x['Sufficient_Balance'] >=p3:
                    x['Sufficient_Balance'] -= p3
                    print(f"Withdrawal successful. Remaining Balance:{x['Sufficient_Balance']}")
                    break
                else:
                    print("Insufficient balance. Please check your balance once.")
                    break
        else:
            print("Account not found.")
        print(Bank.Holder_Details)
    def Detalis(self):
        t1=input("Enter Holder name:")
        t2=int(input("Enter Account Number:"))
        for x in Bank.Holder_Details:
            if x['Holder_Name']==t1 and x["Account_Number"]==t2:
                for a,b in x.items():
                    print(a,'==>',b)
    def Check_Balance(self):
        t10=input('Enter Holder name:')
        t20=int(input('Enter Account Number:'))
        for x in Bank.Holder_Details:
            if x['Holder_Name']==t10 and x['Account_Number']==t20:
                print('Balance==>:',x['Sufficient_Balance'])
obj=Bank()
while True:
    choice = input("choose an option (1-6): ")
    if choice == '1':
        obj.create_new_Account()
    elif choice == '2':
        obj.Deposit()
    elif choice == '3':
        obj.with_Draw()
    elif choice == '4':
        obj.Detalis()
    elif choice == '5':
        obj.Check_Balance()
    elif choice == '6':
        print("Thank You for using the banking system.")
        break
    else:
        print("Invaild option. Please choice between 1 to 6.")
        