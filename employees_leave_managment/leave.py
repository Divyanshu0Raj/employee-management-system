import mysql.connector
import getpass as getpass
from database import connect_db

def apply_for_leaves(cursor, con, emp_id):

    query = """
    INSERT INTO leave_requests
    (emp_id, start_date, end_date, status)
    VALUES (%s, %s, %s, %s)
    """

    st = input("Enter your starting leave date (YYYY-MM-DD): ")
    end = input("Enter your ending leave date (YYYY-MM-DD): ")

    values = (emp_id, st, end, "Pending")

    cursor.execute(query, values)

    con.commit()

    print("✅ Leave applied successfully")


def get_attendance(cursor, emp_id):
    """Fetch all attendance records for an employee."""
    query = """
    SELECT * 
    FROM employees_attendence
    WHERE emp_id = %s
    """
    cursor.execute(query, (emp_id,))
    return cursor.fetchall()

def login(cursor, name, password):
    """Authenticate user and return emp_id."""
    query = """
    SELECT emp_id 
    FROM employees
    WHERE emp_name = %s AND password = %s
    """
    cursor.execute(query, (name, password))
    result = cursor.fetchone()
    return result[0] if result else None  # Return emp_id or None


def leave_menu(cursor, con,emp_id):
    """Interactive menu for employee attendance system."""
    current_emp_id = None
    current_emp_name = None

    while True:
        print("\n" + "="*40)
        print("1. View attendance records")
        print("2. Apply for Leaves")
        print("3. Exit")
        print("="*40)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
                attendance = get_attendance(cursor, emp_id)
                if not attendance:
                    print("\n⚠️ No attendance records found")
                else:
                    print(f"\n📋 Attendance Records for {current_emp_name}:")
                    for record in attendance:
                        print(record)
        elif choice == "2":

            leaves = get_attendance(cursor, current_emp_id)
            if len(leaves) < 5:  # Assuming max 5 leaves allowed
                apply_for_leaves(cursor, con, current_emp_id)
            else:
                print("You have already taken maximum leaves allowed.")
        elif choice == "3":
            break
        else:
            Print("\n❌ Invalid choice. Please try again.")

def __main__():
    connection = connect_db()
    cursor = connection.cursor()
    leave_menu(cursor, connection,emp_id)


if __name__ == "__main__":
    __main__()