# person class:
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)

# Employee (Base) class:
class Employee:
    def __init__(self,name,age,employee_id=None,salary=0):
        self.name = name
        self.age = age

    # Encapsulation:
        self.__employee_id = employee_id
        self.__salary = salary

    # Getter for Employee ID:
    def get_employee_id(self):
        return self.__employee_id

    # Setter for Employee ID:
    def set_employee_id(self,employee_id):
        self.__employee_id = employee_id

    # Getter for Salary:
    def get_salary(self):
        return self.__salary

    # Setter for Salary:
    def set_salary(self,salary):
        self.__salary = salary

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Employee ID:",self.__employee_id)
        print("Salary:",self.__salary)


# Manager class:
class Manager(Employee):
    def __init__(self, name, age, employee_id, salary,department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:",self.department)

# Developer class:
class Developer(Employee):
    def __init__(self, name, age, employee_id, salary,programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print("Programming language:",self.programming_language)

    
print("--- Python OOP Project: Employee Management System ---")

employees = []

while True:
    print("\nChoose an operation:")
    print("1. Create an person")
    print("2. Create an Employee")
    print("3. Create an Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = int(input("\nEnter your choice: "))

    match choice:
        case 1:
            name = input("\nEnter name: ")
            age = int(input("Enter Age: "))

            person = Person(name,age)
            employees.append(person)

            print(f"\nPerson created with name: {name} and age: {age}")

            print("\n--- Choose another operation ---")

        case 2:
            name = input("\nEnter name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))

            employee = Employee(name,age,employee_id,salary)
            employees.append(employee)

            print(f"\nEmployee created with name: {name}, age: {age}, ID: {employee_id}, and salary: ${salary}.")

            print("\n--- Choose another operation ---")

        case 3:
            name = input("\nEnter name: ")
            age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")

            manager = Manager(name,age,employee_id,salary,department)
            employees.append(manager)

            print(f"\nManager created with name: {name}, age: {age}, ID: {employee_id}, salary: ${salary}, and department: {department}")

            print("\n--- Choose another operation ---")

        case 4:
            if len(employees) == 0:
                print("Record not found")

            else:
                print("\nChoose details to show:")
                print("1. Person")
                print("2. Employee")
                print("3. Manager")

                choice2 = int(input("Enter your choice: "))

                match choice2:
                    case 1:
                        for data in employees:
                            if type(data) == Person:
                                print("\nPerson Details:")
                                data.display()

                    case 2:
                        for data in employees:
                            if type(data) == Employee:
                                print("\nEmployee Details:")
                                data.display()

                    case 3:
                        for data in employees:
                            if type(data) == Manager:
                                print("\nManager Details:")
                                data.display()

                    case _:
                        print("Invalid choice. Please enter valid choice!")

                print("\n--- Choose another operation ---")

        case 5:
            print("\nExiting the system. All resources have been freed.\n")
            print("Goodbye!")
            break

        case _:
            print("\nInvalid choice. Please enter valid choice!")