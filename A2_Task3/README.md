Name: Ron Mendoza

Class Name: CS3610 (Software Engineering)

Assignment: CS3610 Assignment 2 Task 3

Description: 
- Implementation of the Composite design pattern that models a company's organizational structure. 
- Departments contain sub-departments (teams) and employees, while employees are leaf nodes with no children. Individual employees and whole departments are treated as one.

Functions: 
- getTotalSalary() returns the total salary of a single employee, a team, a department, or the whole company.
- doOperation(task) assigns a task to an employee or to an entire team in exactly the same way. A department forwards the task to all of its children recursively.
