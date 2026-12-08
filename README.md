# OOP-wrapper

## 📌 Project Overview

The **Employee Management System** is a menu-driven Python application developed using Object-Oriented Programming (OOP) concepts.

This project allows users to create Person, Employee, and Manager objects and display their details through a simple console-based interface.

It demonstrates important Python OOP concepts such as classes, objects, constructors, inheritance, encapsulation, method overriding, and the use of `super()`.

## 🎯 Project Objectives

- Understand and implement Object-Oriented Programming concepts.
- Create classes and objects in Python.
- Implement inheritance and method overriding.
- Protect sensitive employee information using encapsulation.
- Build an interactive, menu-driven console application.

## 🚀 Features

- **Create a Person:** Store a person's name and age.
- **Create an Employee:** Store employee details, including name, age, employee ID, and salary.
- **Create a Manager:** Store manager details along with their department.
- **Show Details:** Display saved records based on the selected category.
- **Exit:** Safely exit the application.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Concepts:** Object-Oriented Programming (OOP)
- **Code Editor:** Visual Studio Code

## 📚 OOP Concepts Implemented

### 1. Classes and Objects
Created separate classes such as `Person`, `Employee`, and `Manager` to organize data and functionality.

### 2. Constructor (`__init__`)
Used constructors to initialize object attributes when creating new objects.

### 3. Inheritance
The `Manager` class inherits from the `Employee` class, allowing it to reuse employee attributes and methods.

### 4. Encapsulation
Used private attributes (`__employee_id` and `__salary`) to protect sensitive employee information.

Getter and setter methods provide controlled access to these attributes.

### 5. Method Overriding
The `Manager` class overrides the `display()` method to display additional department information.

### 6. Super()
Used `super()` to call the parent class constructor and reuse the parent class's `display()` method.

### 7. Match-Case
Used Python's `match-case` statement to handle menu choices and perform different operations.

## 📂 Project Structure

```text
Employee-Management-System/
│
├── main.py
│
└── README.md
```

## ⚙️ How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone <your-github-repository-url>
```

**Step 2:** Open the project folder.

```bash
cd Employee-Management-System
```

**Step 3:** Run the Python file.

```bash
python main.py
```

**Note:** Python 3.10 or later is required because the project uses the `match-case` statement.

## 💻 Menu Options

When you run the program, the following menu appears:

```text
--- Python OOP Project: Employee Management System ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit
```

Select an option to perform the desired operation.

## 📸 Sample Output

```text
Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 2

Enter name: Jane Smith
Enter Age: 28
Enter Employee ID: E123
Enter Salary: 50000

Employee created with name: Jane Smith,
age: 28, ID: E123, and salary: $50000.0.
```

## 🔮 Future Improvements

- Add a Developer class with programming language details.
- Implement employee record updating and deleting.
- Add method overloading using suitable Python techniques.
- Improve input validation and error handling.
- Add a more advanced user interface.

## 👩‍💻 Author

**Thesiya Jenny**

---

⭐ *This project was developed as part of an Object-Oriented Programming (O