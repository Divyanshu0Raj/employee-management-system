import mysql.connector
import getpass as getpass
from database import connect_db
from employees_attendence_system.attendence import get_attendance,add_attendance,attendence_menu
from employees_leave_managment.leave import apply_for_leaves,login,leave_menu
from employees_salary_managment_system.salary import get_salary,salary_menu

def get_role(cursor, emp_id):
    query = "select role from employees where emp_id = %s"
    cursor.execute(query, (emp_id,))
    result = cursor.fetchone()
    return result[0] if result else None

def menu(cursor,con,role,emp_id):

    while True:
        if role=="admin":
            print("="*40)
            print("Welcome to the Employees Managment System")
            print("1.to view all employees")
            print("2.to add an employee")
            print("3.to delete an employee")
            print("4. to apply for leaves")
            print("5. to view all leave requests")
            print("6. to check salary")
            print("7.to view all employee salary")
            print("8.to check attendance")
            print("9. to check all employees attendence\n")
            print("10. to exit\n")
            print("="*40)

            choice = int(input("Enter your choice: "))
            if choice==1:
                query = """select * from employees """
                cursor.execute(query)
                result = cursor.fetchall()
                print("\nEmployee Details:\n")
                for row in result:
                    print(row)

            elif choice==2:

                query = """insert into employees values (%s,%s,%s,%s,%s) """
                name = input("Enter employee name: ")
                department_id = int(input("Enter department id: "))
                salary=int(input("Enter salary: "))
                hire_date=input("Enter hire date: ")
                passenger=input("Enter passenger: ")

                value=(name,department_id,salary,hire_date,passenger)
                cursor.execute(query, value)
                print("\nEmployee added successfully")

            elif choice==3:

                query="""delete from employees where emp_id = %s"""
                id=int(input("Enter employee id: "))
                cursor.execute(query, (id,))
                print("\nEmployee deleted successfully")

            elif choice==4:
                apply_for_leaves(cursor,con,emp_id)

            elif choice==5:
                query = """select * from leave_requests """
                cursor.execute(query)
                result = cursor.fetchall()

                print("\nLeave Request Details:\n")
                for row in result:
                    print(row)
            elif choice==6:
                salary_menu(cursor,emp_id)
            elif choice==7:
                query="""select * from payroll"""
                cursor.execute(query)
                result = cursor.fetchall()
                print("\nPayroll Details:\n")
                for row in result:
                    print(row)
            elif choice==8:
                attendence_menu(cursor, con,emp_id)
            elif choice==9:
                query="""select * from employees_attendence"""
                cursor.execute(query)
                result = cursor.fetchall()
                print("\nEmployee Attendence Details:\n")
                for row in result:
                    print(row)
            elif choice==10:
                break
            else:
                print("Invalid choice. Please try again.")
        elif role=="employee":
            print("="*40)
            print("Welcome to the Employees Managment System")
            print("1.to access attendance")
            print("2.to access leaves")
            print("3.to access payroll")
            print("4. to exit")
            print("="*40)

            choice = int(input("Enter your choice: "))

            if choice==1:
                attendence_menu(cursor, con,emp_id)
            elif choice==2:
                leave_menu(cursor, con,emp_id)
            elif choice==3:
                salary_menu(cursor,emp_id)
            elif choice==4:
                break
            else:
                print("sorry please talk to adminstrator")
                print("="*40)

def main():

    try:
        connection = connect_db()
        cursor = connection.cursor()
        print("✅ Connected to database")
        name = input("Enter name: ").strip()
        password = input("Enter password: ")

        emp_id = login(cursor, name, password)
        if not emp_id:
           print("\n❌ Invalid name or password")

        else:
            print(f"\n✅ Login successful! Welcome, {name}")
        role=get_role(cursor, emp_id)
        print(role)
        menu(cursor,connection,role,emp_id)
    except mysql.connector.Error as e:
        print(f"❌ Database Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    finally:
        try:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()
                print("✅ Database connection closed")
        except Exception as e:
            print(f"Error closing connection: {e}")

if __name__ == "__main__":
    main()
else:
    print("This module is not meant to be imported. Please run it directly.")