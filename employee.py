"""Class contains all attributs for personel in this dataset."""
class Employees:
    def __init__(
        self, name: str, age: int, team: str, role: str, salary: float, performance: int
    ):
        self.name = name
        self.age = age
        self.team = team
        self.role = role
        self.salary = salary
        self.performance = performance
    
    def __repr__(self):
        return (
            f"{self.name} | {self.team} | {self.role} | "
            f"{self.salary:,.0f} SEK | perf {self.performance} "
    )

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "team": self.team,
            "role": self.role,
            "salary": self.salary,
            "performance": self.performance,
        }
