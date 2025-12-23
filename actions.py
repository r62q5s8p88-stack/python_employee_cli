from handlers import STAFF_FILE, json_save
from employee import Employees

"""
===================================================
===================================================
All functions to change or manipulate the employees 
===================================================
===================================================
"""


class Actions:
    def __init__(self, staff: list):
        self.staff = staff

    def see_all_employees(self):
        """
        Sorts data by age and returns all employees
        """
        return sorted(self.staff, key=lambda emp: emp.age, reverse=True)

    def add_emp(
        self, name: str, age: int, team: str, role: str, salary: float, performance: int
    ):
        """
        Adds a new employee to the dataset, saves the new data
        """
        self.staff.append(Employees(name, age, team, role, salary, performance))
        self.save()
        return True

    def raise_salary_emp(self, name: str, amount: float):
        """
        Gives raise to an employee
        """
        for emp in self.staff:
            if emp.name.lower() == name.lower():
                emp.salary += amount
                self.save()
                return True
        return False

    def remove_emp(self, name: str):
        """
        Removes employee form dataset
        """
        before = len(self.staff)
        self.staff = [emp for emp in self.staff if emp.name.lower() != name.lower()]
        if len(self.staff) == before:
            return False
        self.save()
        return True

    def save(self):
        """
        Saves JSON and converts data to list of dicts
        Helper function to keep the code DRY
        """
        json_save(STAFF_FILE, [emp.to_dict() for emp in self.staff])

    def calc_team_salary_total(self):
        """
        Calculates total salary cost per team
        """
        report = {}

        for emp in self.staff:
            team = emp.team
            report[team] = report.get(team, 0) + emp.salary

        return report

    def calc_employee_per_team(self):
        """
        Calculate how many employees per team
        """
        report = {}

        for emp in self.staff:
            team = emp.team
            report[team] = report.get(team, 0) + 1

        return report

    def calc_team_performance_avg(self):
        """
        Calculate the average performance score per team.

        Returns:
            dict[str, float]: Average performance score per team.
        """
        totals = {}

        for emp in self.staff:
            team = emp.team
            totals.setdefault(team, {"sum": 0, "count": 0})
            totals[team]["sum"] += emp.performance
            totals[team]["count"] += 1

        averages = {}
        for team, data in totals.items():
            averages[team] = round(data["sum"] / data["count"], 2)

        return averages

    def filter_by_min_salary_value(self, salary: int):
        """
        Filters salaries in range set by input

        Returns a sorted list by salary
        """
        filtered = [emp for emp in self.staff if emp.salary >= salary]
        return sorted(filtered, key=lambda emp: emp.salary, reverse=True)

    def sort_team_salary(self, team: str, salary: int):
        """
        Filters salaries in range set by input if team correlates

        Returns a sorted list by_salaries
        """
        filtered = [
            emp
            for emp in self.staff
            if emp.team.lower() == team.lower() and emp.salary >= salary
        ]
        return sorted(filtered, key=lambda emp: emp.salary, reverse=True)

    def calc_team_min_salary(self):
        """
        Calculates the lowest salary per team, and returns it
        """
        report = {}

        for emp in self.staff:
            team = emp.team
            if team not in report:
                report[team] = emp.salary
            else:
                report[team] = min(report[team], emp.salary)

        return report

    def calc_team_max_salary(self):
        """
        Calculates the highest salary per team and returns it
        """
        report = {}

        for emp in self.staff:
            team = emp.team
            if team not in report:
                report[team] = emp.salary
            else:
                report[team] = max(report[team], emp.salary)

        return report
    
    def employee(self, name, age, team, role, salary, performance):
        self.name = input("Name: ")
        try:
            self.age = input("Age:")
        except ValueError as e:
            print(f"Error: {e}")
        self.team = input("Team: ")
        self.role = input("Role: ")
        try:
            self.salary = float(input("Salary: "))
        except ValueError as e:
            print(f"Error: {e}")
        try:
            self.performance = int( input("Performance: "))
        except ValueError as e:
            print(f"Error: {e}")
        
