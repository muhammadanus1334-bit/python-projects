book=[]
def addbook():
    
    id1=int(input("enter book id:"))
    title=input("enter your title:")
    author=input("enter your author:")
    books={
      "id_":id1,
      "title_":title,
      "author_":author,
      "availaible":True
    }
    book.append(books)
def view():
    if len(book) == 0:
        print("no book are availaible")
        return
    else:
        for books in book:
            status="availaible" if books["availaible"] else "issued"
            print(books["id_"])
            print(books["title_"])
            print(books["author_"])
            print(status)
def search():
    h=int(input("enter id"))
    for books in book:
        if(books["id_"]==h):
           print(books["id_"])
           print(books["title_"])
           print(books["author_"])
           return 
        
    print("noo book found")
def  issue():
   i=int(input("enter book id"))
   for books in book:
      if (books["id_"]==i):
        if(books["availaible"]):
            books["availaible"]=False
            print("book issued succesfully")
        else:
            print("no book issued succesfully")
def returnbook():
   j=int(input("enter book id"))
   for books in book:
      if (books["id_"]==j):
              if(books["availaible"]is False):
                  books["availaible"]=True
                  print("book return  succesfully")
              else:
                  print("book are already availables")
                  return
def deletebook():
      o=int(input("enter book id:"))
      for index,books in enumerate(book):
        if(books["id_"]==o):
          del book[index]
          print("delete suceesffully")    
           
while True:
    print("library system")
    print("choice 1 for add book")
    print("choice 2 for view book")
    print("choice 3 for search book")
    print("choice 4 for return book")
    choice=int(input("enter your choice"))
    
    if(choice==1):
      addbook()
    elif(choice==2):
      view()
    elif(choice==3):
        search()
    elif(choice==4):
        issue()
    elif(choice==5):
      returnbook()
    elif(choice==6):
        deletebook()
    elif(choice==7):
        break