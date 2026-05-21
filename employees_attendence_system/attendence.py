
import mysql.connector
from getpass import getpass
from database import connect_db

def get_attendance(cursor, emp_id):
    """Fetch all attendance records for an employee."""
    query = """
    SELECT * 
    FROM employees_attendence
    WHERE emp_id = %s
    """
    cursor.execute(query, (emp_id,))
    return cursor.fetchall()

def add_attendance(cursor, con, emp_id):
    """Increment attendance count for an employee."""
    query = """
    UPDATE employees_attendence 
    SET attendence = attendence+ 1 
    WHERE emp_id = %s
    """
    cursor.execute(query, (emp_id,))
    con.commit()  # Commit the transaction
    print("✅ Attendance marked successfully")

def attendence_menu(cursor, con,emp_id):
    """Interactive menu for employee attendance system."""
    current_emp_id = None
    current_emp_name = None

    while True:
        print("\n" + "="*40)
        print("1. View attendance records")
        print("2. Mark attendance")
        print("3. Exit")
        print("="*40)

        choice = input("Enter your choice: ").strip()


        if choice == "1":
           attendance = get_attendance(cursor, emp_id)
           if not attendance:
             print("\n⚠️ No attendance records found")
           else:
              print(f"\n📋 Attendance Records for {emp_id}:")
              for record in attendance:
                    print(record)

        elif choice == "2":

            add_attendance(cursor, con, emp_id)
            attendance = get_attendance(cursor, emp_id)
            print("📊 Updated attendance records:")
            for record in attendance:
                 print(record)

        elif choice == "3":
            print("\n👋 Thank you for using this program")
            break

        else:
            print("\n❌ Invalid choice. Please try again.")

def main():
    con = None
    cur = None
    try:
        con = connect_db()
        cur = con.cursor()
        print("✅ Connected to database")
        attendence_menu(cur, con)
    except mysql.connector.Error as e:
        print(f"❌ Database Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    finally:
        try:
            if cur:
                cur.close()
            if con and con.is_connected():
                con.close()
                print("✅ Database connection closed")
        except Exception as e:
            print(f"Error closing connection: {e}")

if __name__ == "__main__":
    main()