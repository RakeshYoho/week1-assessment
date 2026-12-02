
def bonus(salary, rate=0.1, *extras, **options):
    # base bonus + any extra amounts passed in
    result = salary * rate + sum(extras)

    # if a cap is given, result should not go above it
    if "cap" in options:
        result = min(result, options["cap"])
    return result


class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name} earns {self.salary} per month"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)   # reuse the parent's init
        self.team_size = team_size

    # override the parent method
    def get_details(self):
        return f"{super().get_details()} and manages {self.team_size} people"


employees = [
    {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
    {"id": 3, "name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
    {"id": 4, "name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
    {"id": 5, "name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
    {"id": 6, "name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
    {"id": 7, "name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
    {"id": 8, "name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"},
]

if __name__ == "__main__":
    # bonus checks
    print("Bonus:", bonus(50000))                              # 5000
    print("Bonus with extras:", bonus(50000, 0.1, 500, 250))   # 5750
    print("Bonus with cap:", bonus(50000, 0.1, 500, cap=5200)) # 5200

    emp = Employee("Arun", 30000)
    print(emp.get_details(), "| annual:", emp.annual_salary())
    boss = Manager("Divya", 75000, 5)
    print(boss.get_details())

    above_50k = [e["name"] for e in employees if e["salary"] > 50000]
    print("Above 50000:", above_50k)

    raised = list(map(lambda e: e["salary"] * 1.1, employees))
    print("After 10% raise:", [round(s) for s in raised])

    chennai = list(filter(lambda e: e["city"] == "Chennai", employees))
    print("Chennai:", [e["name"] for e in chennai])

    try:
        bad = Employee("Test", -500)
    except InvalidSalaryError as err:
        print("Error:", err)
    finally:
        print("Transaction finished")

    salaries = [30000, 0, 45000, 60000, 0, 90000, 52000]
    for s in salaries:
        if s == 0:
            continue
        print("Checking salary:", s)
        if s > 85000:
            print("Found first salary above 85000:", s)
            break