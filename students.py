class Student:
  try:
    def __init__(self, studentID, name):
        self.studentID = studentID
        self.name = name
        self.borrowedBooks = []

    def showInfo(self):
        print(f"""
        Id : {self.studentID}
        Name : {self.name}
        Borrowed books : {len(self.borrowedBooks)}
        """)

    def borrowBook(self, book):
        if book.isAviable:
            book.borrow()
            self.borrowedBooks.append(book)
        else:
            print("Book is not available")

    def returnBook(self, book):
        if book in self.borrowedBooks:
            book.returnBook()
            self.borrowedBooks.remove(book)
        else:
            print("This student does not have this book")
  except:
    print("please enter correct data")