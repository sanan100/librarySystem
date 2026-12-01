class Book:
  try:
    def __init__(self, bookId, title, author, pagecount):
        self.bookId = bookId
        self.title = title
        self.author = author
        self.pagecount = pagecount
        self.isAviable = True

    def showInfo(self):
        print(f"""
        Id : {self.bookId}
        Title : {self.title}
        Author : {self.author}
        PageCount : {self.pagecount}
        """)
        if self.isAviable:
            print("Status: Available")
        else:
            print("Status: Borrowed")

    def borrow(self):
        if self.isAviable:
            self.isAviable = False
            print(f"{self.title} borrowed")
        else:
            print("this book is already borrowed")

    def returnBook(self):
        if not self.isAviable:
            self.isAviable = True
            print(f"{self.title} returned")
        else:
            print("this book is already in the library")
  except:
    print("please enter correct data")