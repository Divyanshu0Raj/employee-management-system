
from getpass import getpass


def get_salary(cursor, emp_id):
    cursor.execute("SELECT * FROM payroll WHERE emp_id = %s", (emp_id,))

    return cursor.fetchall()


def salary_menu(cursor,emp_id):
    print("=" * 40)
    print("  Welcome to Salary Management System")
    print("=" * 40)
    print("1. View your salary")
    print("2. Exit")

    while True:
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            print(f"\n✅ Login successful! Welcome, {emp_id}")
            salary = get_salary(cursor, emp_id)
            if not salary:
                print("No salary record found.")
                continue

            base_salary=salary[0][6]-salary[0][4]+salary[0][5]
            bonus=salary[0][4]
            dediction=salary[0][5]
            final_pay=salary[0][6]
            print(f"Your Base Salary: {base_salary}\nYour Bonus: {bonus}\nYour Dediction: {dediction}\nYour salary is: {final_pay}")

        elif choice == "2":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")


def main():
    connection = connect_db()
    cursor = connection.cursor()
    try:
        name=input("\nEnter employee name: ").strip()
        password = getpass("Enter employee password: ").strip()


        salary_menu(cursor)
    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    main()
else:
    print("This module is not meant to be imported. Please run it directly.")