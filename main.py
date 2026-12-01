import msvcrt
import os
from library import Library
from book import Book
from students import Student

library = Library("SDU library")

def menu():
    options = ["Add book", "Show All book", "Search Book", "Add Student",
               "Show All Student", "Search Student", "Borrow Book",
               "Return Book", "Exit"]
    selected = 0
    while True:
        os.system("cls")
        print("====== MENU ======\n")
        for i, option in enumerate(options):
            print(">" if i == selected else " ", i + 1, option)

        key = msvcrt.getch()
        if key in (b'\xe0', b'\x00'):
            key = msvcrt.getch()
            if key == b'H':
                selected = (selected - 1) % len(options)
            elif key == b'P':
                selected = (selected + 1) % len(options)
        elif key == b'\r':
            return selected

def app():
    while True:
      try:
        choice = menu()
        os.system("cls")
        if choice == 0:
            book = Book(int(input("Book ID: ")), input("Title: "),
                        input("Author: "), int(input("Page count: ")))
            library.addBook(book)
        elif choice == 1:
            library.showBooks()
        elif choice == 2:
            library.searchBook(int(input("Book ID: ")))
        elif choice == 3:
            library.addStudent(Student(int(input("Student ID: ")), input("Name: ")))
        elif choice == 4:
            library.showStudents()
        elif choice == 5:
            library.searchStudent(int(input("Student ID: ")))
        elif choice == 6:
            library.borrowBook(int(input("Student ID: ")), int(input("Book ID: ")))
        elif choice == 7:
            library.returnBook(int(input("Student ID: ")), int(input("Book ID: ")))
        elif choice == 8:
            break
      except:
        print("please enter correct data")
        input("\nDavam etmək üçün Enter basin...")


app()