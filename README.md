# Employee CLI

A modular command line application for managing employees.

The program allows viewing, editing, filtering and analyzing employees stored in a JSON file.


---


# Features

- View all employees
- Add and remove employees
- Give salary raises
- Filter employees by salary and team
- Team based summaries
    - Total salary per team
    - Employee count per team
    - Average performance per team
    - Min and Max salary per team
- Export to CSV


---


# Project Structure
.
├── main.py # Program entry point and menu routing
├── menu.py # CLI menus
├── actions.py # Business logic
├── employee.py # Employee model
├── handlers.py # JSON / CSV file handling
├── staff.json # Example data
└── README.md


---


# Running the Program

```bash
python3 main.py
```


---