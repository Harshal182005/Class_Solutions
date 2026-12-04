# 1. Student Management System
# Create a student management application.

# Requirements:
# - Create a Student class.
# - Store student ID, name, age and marks.
# - Add new students.
# - Display all students.
# - Search students by ID.
# - Find the student with the highest marks.
# - Calculate the average marks.
# Data types: List, Dictionary.

# class Student:
#     def __init__(self, student_id, name, age, marks):
#         self.student_id = student_id
#         self.name = name
#         self.age = age
#         self.marks = marks
        
#     def add_student(self,student_list):
#         student_list.append(self)
        
#     def display_students(self,student_list):
#         for student in student_list:
#             print(f"ID: {student.student_id}, Name: {student.name}, Age: {student.age}, Marks: {student.marks}")
            
#     def search_student(self,student_list, student_id):
#         for student in student_list:
#             if student.student_id == student_id:
#                 print(f"ID: {student.student_id}, Name: {student.name}, Age: {student.age}, Marks: {student.marks}")
#                 return
#         print("Student not found.")
    
#     def highest_marks_student(self,student_list):
#         max_marks = 0
#         top_student = None
#         for student in student_list:
#             if student.marks > max_marks:
#                 max_marks = student.marks
#                 top_student = student
#         if top_student:
#             print(f"Student with highest marks: ID: {top_student.student_id}, Name: {top_student.name}, Age: {top_student.age}, Marks: {top_student.marks}")
#         else:
#             print("No students found.")
        
#     def average_marks(self,student_list,marks):
#         total = 0
#         for i in marks:
#             total += i
#         avg = total / len(marks)
#         print("Average marks are --->",avg)
        
    
# obj = Student(1, "Harshal", 20, 85)
# obj1 = Student(2, "Sahil", 21, 90)
# obj.add_student([obj, obj1])
# obj.display_students([obj, obj1])
# obj.search_student([obj, obj1], 1)
# obj.highest_marks_student([obj, obj1])
# obj.average_marks([obj, obj1], [85, 90])

# ----------------------------------------------------------------------

# 2. Bank Management System
# Create a simple banking application.

# Requirements:
# - Create an Account class.
# - Create an account with account number, name and balance.
# - Deposit money.
# - Withdraw money.
# - Check balance.
# - Display transaction history.
# - Prevent withdrawal if the balance is insufficient.
# Data types: List, Dictionary, Tuple.

# class Account:
    
#     def __init__(self,acc_no,name,balance):
#         self.acc_no = acc_no
#         self.name = name
#         self.balance = balance
        
#     def deposit(self, amount):
#         self.balance += amount
#         print(f"Deposited {amount}. New balance: {self.balance}")
        
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient balance.")
#         else:
#             self.balance -= amount
#             print(f"Withdrew {amount}. New balance: {self.balance}")
    
#     def check_balance(self):
#         print(f"Total balance is -->{self.balance}")

        
# obj = Account(1, "Harshal", 10000)
# obj.deposit(10000)
# obj.withdraw(10000)
# obj.check_balance()


# --------------------------------------------------


# 3. Library Management System
# Requirements:
# - Create a Book class.
# - Add new books.
# - Display available books.
# - Issue a book.
# - Return a book.
# - Search books by author or title.
# - Count available and issued books.
# Data types: List, Set, Dictionary.\
# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#         self.available = True


# class Library:
#     def __init__(self):
#         self.books = []       # List
#         self.authors = set()  # Set
#         self.book_data = {}   # Dictionary

#     # Add new book
#     def add_book(self, title, author):
#         book = Book(title, author)
#         self.books.append(book)
#         self.authors.add(author)
#         self.book_data[title] = author
#         print("Book added successfully!")

#     # Display available books
#     def display_books(self):
#         print("\nAvailable Books:")
#         for book in self.books:
#             if book.available:
#                 print(book.title, "-", book.author)

#     # Issue book
#     def issue_book(self, title):
#         for book in self.books:
#             if book.title.lower() == title.lower():
#                 if book.available:
#                     book.available = False
#                     print("Book issued successfully!")
#                 else:
#                     print("Book is already issued.")
#                 return
#         print("Book not found.")

#     # Return book
#     def return_book(self, title):
#         for book in self.books:
#             if book.title.lower() == title.lower():
#                 if not book.available:
#                     book.available = True
#                     print("Book returned successfully!")
#                 else:
#                     print("Book was not issued.")
#                 return
#         print("Book not found.")

#     # Search by title or author
#     def search_book(self, search):
#         found = False

#         for book in self.books:
#             if (search.lower() in book.title.lower() or
#                 search.lower() in book.author.lower()):
#                 print(book.title, "-", book.author)
#                 found = True

#         if not found:
#             print("Book not found.")

#     # Count books
#     def count_books(self):
#         available = 0
#         issued = 0

#         for book in self.books:
#             if book.available:
#                 available += 1
#             else:
#                 issued += 1

#         print("Total Books:", len(self.books))
#         print("Available Books:", available)
#         print("Issued Books:", issued)


# # Main program
# library = Library()

# library.add_book("The Great Harshal", "Harshal")
# library.add_book("The Great Akshay", "Akshay")
# library.add_book("Python Programming", "Guido")

# library.display_books()

# library.issue_book("The Great Akshay")

# library.display_books()

# library.return_book("The Great Akshay")

# library.search_book("Guido")

# library.count_books()



# 4. Employee Management System
# Requirements:
# - Create an Employee class.
# - Store employee ID, name, department and salary.
# - Add employees.
# - Search employees by ID.
# - Display employees department-wise.
# - Find the highest-paid employee.
# - Calculate average salary.
# Data types: List, Dictionary.

class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def add_employee(self, employee_list):
        employee_list.append(self)
        
    def search_employee(self, employee_list, emp_id):
        for employee in employee_list:
            if employee.emp_id == emp_id:
                print(f"ID: {employee.emp_id}, Name: {employee.name}, Department: {employee.department}, Salary: {employee.salary}")
                return
        print("Employee not found.")
    
    def display_department_wise(self, employee_list):
        department_dict = {}
        for employee in employee_list:
            if employee.department not in department_dict:
                department_dict[employee.department] = []
            department_dict[employee.department].append(employee)
        
        for department, employees in department_dict.items():
            print(f"\nDepartment: {department}")
            for emp in employees:
                print(f"ID: {emp.emp_id}, Name: {emp.name}, Salary: {emp.salary}")
    
    def highest_paid_employee(self, employee_list):
        max_salary = 0
        top_employee = None
        for employee in employee_list:
            if employee.salary > max_salary:
                max_salary = employee.salary
                top_employee = employee
        if top_employee:
            print(f"Highest Paid Employee: ID: {top_employee.emp_id}, Name: {top_employee.name}, Department: {top_employee.department}, Salary: {top_employee.salary}")
        else:
            print("No employees found.")
    
    def average_salary(self, employee_list):
        total_salary = 0
        for employee in employee_list:
            total_salary += employee.salary
        avg_salary = total_salary / len(employee_list) if employee_list else 0
        print(f"Average Salary: {avg_salary}")

obj1 = Employee(1, "Harshal", "IT", 50000)
obj2 = Employee(2, "Akshay", "HR", 60000)
obj1.add_employee([obj1, obj2])
obj1.display_department_wise([obj1, obj2])
obj1.search_employee([obj1, obj2], 1)
obj1.highest_paid_employee([obj1, obj2])