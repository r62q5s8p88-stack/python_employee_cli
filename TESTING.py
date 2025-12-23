from employee import Employees
from actions import Actions

test_staff = [
    Employees("Alice", 30, "IT", "Dev", 40000, 80),
    Employees("Bob", 35, "IT", "DevOps", 45000, 70),
    Employees("Clara", 28, "HR", "HR", 38000, 90),
]

actions = Actions(test_staff)
dic = actions.calc_team_performance_avg()

for k, v in dic.items():
    print(f"{k}: {v}")
    

