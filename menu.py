def main_menu():
    print("\n1. View all Employees")
    print("2. Edit an Employee")
    print("3. Sort or Filter employees")
    print("4. Export employees CSV")
    print("0. Exit")
    try:
        return int(input("\nChoice: "))
    except ValueError:
        return -1


def sort_filter_menu():
    print("\n1. View all Employees")
    print("2. Total Salary per Team")
    print("3. Employees per Team")
    print("4. Average performance per Team")
    print("5. Lowest Salary per Team")
    print("6. Highest Salary per Team")
    print("7. Filter by Salary")
    print("8. Sort by Salary, Team")
    print("0. Exit")
    try:
        return int(input("\nChoice: "))
    except ValueError:
        return -1


def edit_menu():
    print("\n1. View all Employees")
    print("2. Add an employee")
    print("3. Give a raise")
    print("4. Remove employee")
    print("0. Exit")
    try:
        return int(input("\nChoice: "))
    except ValueError:
        return -1
    


