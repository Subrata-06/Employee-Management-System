#import sqlite3
import sqlite3

#create a database connection
connection= sqlite3.connect("employees.database")

#create cursor
cursor = connection.cursor()


#create the employee table
cursor.execute(""" 
CREATE TABLE IF NOT EXISTS employees ( 
id INTEGER PRIMARY KEY AUTOINCREMENT, 
name TEXT, 
email TEXT, 
department TEXT, 
salary INTEGER 
) 
""") 
connection.commit() 

#add employee--
def add_employee(): 
 name = input("Enter name: ") 
 department = input("Enter department: ") 
 email = input("Enter email: ") 
 salary = int(input("Enter salary: "))

 cursor.execute( 
 "INSERT INTO employees (name, email, department, salary) VALUES (?, ?, ?, ?)", 
 (name, email, department, salary) 
 ) 
 connection.commit()

 print("Employee added successfully!")

#view employee--
def view_employees(): 
    cursor.execute("SELECT * FROM employees") 
    rows = cursor.fetchall() 
 
    for row in rows: 
        print(row) 
 
#update employee salary--
def update_salary(): 
    emp_id = int(input("Enter employee ID: ")) 
    new_salary = int(input("Enter new salary: ")) 
 
    cursor.execute( 
        "UPDATE employees SET salary = ? WHERE id = ?", 
        (new_salary, emp_id) 
    ) 
    connection.commit() 
    print("Salary updated successfully!")

#delete employee--
def delete_employee(): 
 emp_id = int(input("Enter employee ID to delete: ")) 
 cursor.execute("DELETE FROM employees WHERE id = ?", (emp_id,)) 
 connection.commit() 
 print("Employee deleted!")




while True: 
 print("\n--- Employee Management System ---") 
 print("1. Add Employee") 
 print("2. View Employees") 
 print("3. Update Salary") 
 print("4. Delete Employee") 
 print("5. Exit") 
 choice = input("Enter your choice: ") 
 if choice == '1': 
   add_employee() 
 elif choice == '2': 
   view_employees() 
 elif choice == '3': 
    update_salary() 
 elif choice == '4': 
    delete_employee() 
 elif choice == '5': 
    print("Exiting system...") 
    break 
 else: 
    print("Invalid choice!")