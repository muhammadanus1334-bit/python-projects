acount=[]
class Account:
    

    def __init__(self,name,amount,acno):
        self.name=name
        self.__amount=amount
        self.__acno=acno
        aco={
            "name":self.name,
            "amount":self.__amount,
            "acno":self.__acno
        }
        acount.append(aco)
    def deposite(self):
        a=int(input("enter account no:"))
        b=int(input("enter amount:"))
        for i in acount:
            if(i["acno"]==a):
                i["amount"]= i["amount"]+b
        
        print("account is not fouund")
    def withdraw(self):
        c=int(input("enter account no:"))
        d=int(input("enter amount:"))
        for i in acount:
            if(i["acno"]==c):
                i["amount"]= i["amount"]-d
                return
        
        print("account is not fouund")
    def show(self):
        q=int(input("enter account no:"))
        for i in acount:
            if(i["acno"]==q):
                print(i["name"])
                print(i["amount"])
                return
        print("acount not found")

while True:
    print("\n===== ACCOUNT MENU =====")
    print("1. SAccount open")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("5.show account")
    choice=int(input("enter your choice:"))
    if (choice==1):

       name = input("Enter name: ")
       account_no =int( input("Enter account no: "))
       balance = float(input("Enter balance: "))
       p=Account(name,balance,account_no)

    elif(choice==2):
      p.deposite()
    elif(choice==3):
      p.withdraw()
    elif(choice==4):
      break
    elif(choice==5):
      p.show()



        
    

