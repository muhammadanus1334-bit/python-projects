students=[]
import ast
class student:
    def __init__(self,name,age,roll, mark):
        self.name=name
        self.age=age
        self.__roll=roll
        self.mark=mark
        j={
            "name":self.name,
            "age":self.age,
            "roll":self.__roll,
            "mark":self.mark
        }
        students.append(j)
        student.save()
    @staticmethod
    def save():
        with open("student45.txt","w") as file:
           
               file.write(str(students))
            

        
    @staticmethod
    def text():
        try:
            with open("student45.txt", "r") as file:
              data = file.read()

            if data:
                return ast.literal_eval(data)

            return []

        except FileNotFoundError:
          return []
    @staticmethod
    def view():
        k=int(input("enter book id:"))
        p=student.text()
        for i in p:
    
            if(i["roll"]==k):
                print(i["name"])
                print(i["age"])
                print(i["roll"])
                print(i["mark"])
                return
        print("not found")
    @staticmethod
    def upda():
        o=int(input("enter book id:"))
        
        for i in students:
            if(i["roll"]==o):
                
                i["name"]=input("enter the name:")
                i["age"]=int(input("enter the age"))
                i["mark"]=int(input("enter the marks"))
                print("update sucessfully")
                
                student.save()
    @staticmethod
    def all():
        students.clear()
        with open("student45.txt","w")as file:
            file.write(str(students))
            return
    @staticmethod
    def lol():
        r=int(input("enter book id:"))
        for index,book in enumerate(students):
            if(book["roll"]==r):
                del students[index]
                student.save()
                break


students=student.text()
while True:
    print("\n1. Add")
    print("2. View")
    print("3. Update")
    print("4. clear list")
    print("5. clear specific person")
    print("6. break")
    choice = int(input("Enter choice: "))
    if(choice==1):
        try:
           name = input("Enter name: ")
           age = int(input("Enter age: "))
           roll = int(input("Enter roll: "))
           mark = int(input("Enter marks: "))
           obj=student(name,age,roll,mark)
        except ValueError:
            print("please enter integer")
    elif(choice==2):
        student.view()
    elif(choice==3):
        student.upda()
    elif(choice==4):
        student.all()
    elif(choice==5):
        student.lol()
    elif(choice==6):
        break
    
    
    



    




    

  