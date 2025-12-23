from menu import main_menu, sort_filter_menu, edit_menu
from actions import Actions
from handlers import json_load, STAFF_FILE, csv_export_employees
from employee import Employees


# Helper function
def get_employee_input():
    try:
        return (
            input("Name: "),
            int(input("Age: ")),
            input("Team: "),
            input("Role: "),
            float(input("Salary: ")),
            int(input("Performance: ")),
        )
    except ValueError:
        print("Invalid input.")
        return None


# Helper function
def run_action(action):
    try:
        result = action()
    except ValueError:
        print("Invalid number.")
        return
    if result is False:
        print("Failed.")
    elif result is not None:
        print("Success.")
        print(result)


def main():
    raw_staff = json_load(STAFF_FILE)

    staff = [
        Employees(
            emp["name"],
            emp["age"],
            emp["team"],
            emp["role"],
            emp["salary"],
            emp["performance"],
        )
        for emp in raw_staff
    ]

    actions = Actions(staff)

    while True:
        choice = main_menu()

        if choice == 0:
            print("\nExiting...")
            break

        elif choice == 1:
            print(actions.see_all_employees())

        elif choice == 2:
            choice = edit_menu()

            if choice == 0:
                continue

            edit_actions = {
                1: actions.see_all_employees,
                2: lambda: (data := get_employee_input()) and actions.add_emp(*data),
                3: lambda: actions.raise_salary_emp(
                    input("\nName: "), float(input("\nRaise Amount: "))
                ),
                4: lambda: actions.remove_emp(input("\nName: ")),
            }
            action = edit_actions.get(choice)
            if not action:
                print("Invalid option.")
                continue

            run_action(action)

        elif choice == 3:
            choice = sort_filter_menu()

            if choice == 0:
                continue

            sort_actions = {
                1: actions.see_all_employees,
                2: actions.calc_team_salary_total,
                3: actions.calc_employee_per_team,
                4: actions.calc_team_performance_avg,
                5: actions.calc_team_min_salary,
                6: actions.calc_team_max_salary,
                7: lambda: actions.filter_by_min_salary_value(
                    int(input("\nMin Salary: "))
                ),
                8: lambda: actions.sort_team_salary(
                    input("\nTeam: "), float(input("\nMin Salary: "))
                ),
            }
            action = sort_actions.get(choice)
            if not action:
                print("Invalid option.")
                continue

            run_action(action)

        elif choice == 4:
            success = csv_export_employees(actions.see_all_employees(), "employees.csv")

            if not success:
                print("Failed.")
            else:
                print("File exported as CSV")

        else:
            print("An error occured, try again!")


if __name__ == "__main__":
    main()
