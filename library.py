class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.students = []

    def addBook(self, book):
        self.books.append(book)

    def addStudent(self, student):
        self.students.append(student)

    def showBooks(self):
        if not self.books:
            print("There are no books.")
            return
        for book in self.books:
            book.showInfo()
            print("----------------------")

    def showStudents(self):
        if not self.students:
            print("There are no students.")
            return
        for student in self.students:
            student.showInfo()
            print("----------------------")

    def findBook(self, bookID):
        for book in self.books:
            if book.bookId == bookID:
                return book
        return None

    def findStudent(self, studentID):
        for student in self.students:
            if student.studentID == studentID:
                return student
        return None

    def searchBook(self, bookID):
        book = self.findBook(bookID)
        if book:
            book.showInfo()
        else:
            print("Book not found")

    def searchStudent(self, studentID):
        student = self.findStudent(studentID)
        if student:
            student.showInfo()
        else:
            print("Student not found")

    def borrowBook(self, studentID, bookID):
        student = self.findStudent(studentID)
        if not student:
            print("Student not found")
            return
        book = self.findBook(bookID)
        if not book:
            print("Book not found")
            return
        student.borrowBook(book)

    def returnBook(self, studentID, bookID):
        student = self.findStudent(studentID)
        if not student:
            print("Student not found")
            return
        book = self.findBook(bookID)
        if not book:
            print("Book not found")
            return
        student.returnBook(book)