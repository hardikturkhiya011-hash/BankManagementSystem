# Simple Bank Management System

acc_Data = {}

# Create Acc

def create_acc():
    acc_num = int(input("Enter Account Number:-"))
    if acc_num in acc_Data:
        print("Account Already Exists!")
        return
    name = input("Enter Your Holder Name:-")
    balance = int(input("Enter Account Balance:-"))
    AadharCard = int(input("Enter Yout Aadharcard number:-"))
    acc_Data[acc_num] = {"name": name, "balance": balance, "aadhar": AadharCard}

#Deposite money
def deposite():
    acc_num = int(input("Enter Your Account Number:-"))
    if acc_num in acc_Data:
        amount = int(input("Enter Balance to deposite:-"))
        acc_Data[acc_num]["balance"] += amount
        print("Amount Deposite Successfully!")
    else:
        print("Accont Not Found!")
        
#WithDraw
def withdraw():
    acc_num = int(input("Enter Your Account Number:-"))
    if acc_num in acc_Data:
        amount = int(input("Enter Balance To Withdraw:-"))
        if amount <= acc_Data[acc_num]["balance"]:
            acc_Data[acc_num]["balance"] -= amount
            print("Withraw Successfully!")
        else:
            print("Insufficient balance!")
    else:
        print("Account Not Found!")

#Check Balance
def Check_bal():
    acc_num = int(input("Enter Your Account Number:-"))
    if acc_num in acc_Data:
        print(f"Balance: {acc_Data[acc_num]['balance']}")
    else:
        print("Account Not Found!")
    
#Update sec
def update_bal():
    acc_num = int(input("Enter Your Account Number:-"))
    if acc_num in acc_Data:
        select = int(input("Enter Your Choice(1.name,2.aadharcard):-"))
        if select == 1:
            newname = input("1.Enter Your Upadate Name*")
            acc_Data[acc_num]["name"]=newname
            print("Your Name Update succesfully!",acc_Data[acc_num]['name'])
        elif select == 2:
            newaadharcard = int(input("2.Enter Your Aadharcard number*"))
            acc_Data[acc_num]["aadhar"] = newaadharcard
            print("Your Aadharcard Number Was Change!",acc_Data[acc_num]['aadhar'])
        else:
            print("Invalid Choice!")
    else:
        print("Account Not Found")
        
#Delete Acc
def delete():
    acc_num = int(input("Enter Your Account Number:-"))
    if acc_num in acc_Data:
        del acc_Data[acc_num]
        print("Account Delete Succesfully!")
    else:
        print("Account Not Found!")

def main():
    while True:
        print("\n--- Bank Management System ---")
        print("1. Create Account")
        print("2. Deposite Money")
        print("3. WithDraw Money")
        print("4. Check Balance")
        print("5. Update Account")
        print("6. Delete Account")
        print("7. Exit")

        choice = input("Enter your choice:")

        if choice == "1":
            create_acc()
        elif choice == "2":
            deposite()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            Check_bal()
        elif choice == "5":
            update_bal()
        elif choice == "6":
            delete()
        elif choice == "7":
            print("Thanks For Visiting!")
            break
        else:
            print("Invalid Choice! Please Try Again.")

main()
