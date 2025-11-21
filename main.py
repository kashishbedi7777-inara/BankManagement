from pathlib import Path
import json
import random
import string
class Bank:
    database = 'database.json'
    data = []
    
    try :
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("Sorry we are facing some issues")
    except Exception as err:
        print(f"An error occured as {err}")
    
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))

    @staticmethod
    def __accountno():
        alpha = random.choices(string.ascii_letters,k=5)
        digits = random.choices(string.digits,k=4)
        id= alpha + digits
        random.shuffle(id)
        return "".join(id)
    
    def createaccount(self):
        d = {
            "name":input("please tell me your name:- "),
            "email":input("please tell your email:- "),
            "phone no.":input("please tell me yuur phone no.:- "),
            "pin":int(input("please tell me your pin(4 digit):- ")),
            "Account no.":Bank.__accountno(),
            "Balance":0
            }
        print(f"please note down your account no.:- {d['Account no.']}") 
        if len(str(d['pin'])) != 4:
            print("please review your pin")
        elif len(str(d["phone no."])) != 10:
            print("Please review your phone no.")
        else:
            Bank.data.append(d)
            Bank.__update()

    def deposite_money(self):
        accNo = input("tell you account number:- ")
        pin = int(input("Tell your pin:- "))
        user_data = [i for i in Bank.data if i['Account no.']==accNo and i["pin"]==pin]
        print(user)

        if not user_data:
            print("user not found")
        else:
            amount= int(input("Enter amount to be deposited: "))
            if amount<= 0:
                print("Invalid amount")
            elif amount >10000:
                print("Greater then 10000")
            else:
                user_data[0]['Balance'] += amount
                Bank.__update()
                print("Amount credited")

    def withdraw_money(self):
        accNo = input("tell you account number:- ")
        pin = int(input("Tell your pin:- "))
        user_data = [i for i in Bank.data if i['Account no.']==accNo and i["pin"]==pin]

        if not user_data:
            print("user not found")
        else:
            amount= int(input("Enter amount to be withdraw: "))
            if amount<= 0:
                print("Invalid amount")
            elif amount >10000:
                print("Greater then 10000")
            else:
                if user_data[0]['Balance'] < amount:
                    print("Insufficient Balance")
                else:
                    user_data[0]['Balance'] -= amount
                    Bank.__update()
                    print("Amount debited")

    def details(self):
        accNo = input("tell you account number:- ")
        pin = int(input("Tell your pin:- "))
        user_data = [i for i in Bank.data if i['Account no.']==accNo and i["pin"]==pin]

        if not user_data:
            print("user not found")
        else:
            for i in user_data[0]:
               print(i,user_data[0][i])
    
    def update_details(self):
        accNo = input("tell you account number:- ")
        pin = int(input("Tell your pin:- "))
        user_data = [i for i in Bank.data if i['Account no.']==accNo and i["pin"]==pin]

        if not user_data:
            print("User not found")
        else:
            print("you cannot change Account Number")
            print("Now update your details and skip it if you don't want to update")
            new_data = {
                'name': input("enter your new name:"),
                'email': input("enter your new email:"),
                'phone No.': int(input("enter your new phone no.")),
                'pin': int(input('enter new pin:'))
                
            }
            #handle the skipped values
            for i in new_data:
                if new_data[i] == "":
                    new_data[i] = user_data[0][i]
                else:
                    user_data[0][i]=new_data[i]
            #we have to update new data to database
            for i in user_data[0]:
                if user_data[0][i] == new_data[i]:
                    continue
                else:
                    if new_data[i].isnumeric():
                        user_data[0][i]=new_data[i]
                    else:
                        user_data[0][i] = new_data[i]
            Bank.__update()
            print("Data Updated")

        
user = Bank()

print("press 1 for creating an Account")
print("press 2 to deposit money")
print("press 3  to withdraw money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting the account")

check = int(input("tell your choice:- "))

if check == 1:
    user.createaccount()

if check ==2:
    user.deposite_money()

if check == 3:
    user.withdraw_money()

if check == 4:
    user.details()

if check==5:
    user.update_details()