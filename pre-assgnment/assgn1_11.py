class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def display(self):
        print("First Name:", self.first_name)
        print("Last Name:", self.last_name)
        print("Monthly Salary:", self.salary)

    def modify_salary(self, percentage):
        self.salary = self.salary + (self.salary * percentage / 100)

    def yearly_salary(self):
        return self.salary * 12


# Employee 1
fname1 = input("Enter first name of Employee 1: ")
lname1 = input("Enter last name of Employee 1: ")
salary1 = float(input("Enter monthly salary: "))

# Employee 2
fname2 = input("\nEnter first name of Employee 2: ")
lname2 = input("Enter last name of Employee 2: ")
salary2 = float(input("Enter monthly salary: "))

emp1 = Employee(fname1, lname1, salary1)
emp2 = Employee(fname2, lname2, salary2)

print("\nYearly Salary Before Increment:")
print(emp1.first_name, ":", emp1.yearly_salary())
print(emp2.first_name, ":", emp2.yearly_salary())

# 10% increment
emp1.modify_salary(10)
emp2.modify_salary(10)

print("\nYearly Salary After 10% Increment:")
print(emp1.first_name, ":", emp1.yearly_salary())
print(emp2.first_name, ":", emp2.yearly_salary())