"""Composite Design Pattern - Company organizational structure."""
from abc import ABC, abstractmethod
from typing import List


class OrganizationComponent(ABC):
    """Component: common interface for both leaves and composites."""

    def __init__(self, name: str):
        self._name = name

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def getTotalSalary(self) -> float:
        """Total salary cost of this node (and everything below it)."""

    @abstractmethod
    def doOperation(self, task: str, indent: int = 0) -> None:
        """Perform / delegate a task."""


class Employee(OrganizationComponent):
    """Leaf: an individual employee. Has no children."""

    def __init__(self, name: str, position: str, salary: float):
        super().__init__(name)
        self._position = position
        self._salary = salary

    def getTotalSalary(self) -> float:
        return self._salary

    def doOperation(self, task: str, indent: int = 0) -> None:
        print(f"{'  ' * indent}- {self._name} ({self._position}) is working on: {task}")


class Department(OrganizationComponent):
    """Composite: a department / team containing departments and/or employees."""

    def __init__(self, name: str):
        super().__init__(name)
        self._children: List[OrganizationComponent] = []

    #child management (only meaningful for composites) 
    def add(self, component: OrganizationComponent) -> None:
        if component is self:
            raise ValueError("A department cannot contain itself.")
        self._children.append(component)

    def remove(self, component: OrganizationComponent) -> None:
        self._children.remove(component)

    def getChildren(self) -> List[OrganizationComponent]:
        return list(self._children)

    #uniform operations
    def getTotalSalary(self) -> float:
        return sum(child.getTotalSalary() for child in self._children)

    def doOperation(self, task: str, indent: int = 0) -> None:
        print(f"{'  ' * indent}+ Department '{self._name}' received task: {task}")
        for child in self._children:
            child.doOperation(task, indent + 1)


if __name__ == "__main__":
    #leafs
    alice = Employee("Alice", "Backend Developer", 5000)
    bob = Employee("Bob", "Frontend Developer", 4500)
    carol = Employee("Carol", "QA Engineer", 4000)
    dave = Employee("Dave", "Accountant", 3800)
    erin = Employee("Erin", "CTO", 9000)

    #teams/sub-depts
    backend_team = Department("Backend Team")
    backend_team.add(alice)
    frontend_team = Department("Frontend Team")
    frontend_team.add(bob)
    frontend_team.add(carol)

    #depts
    it_department = Department("IT Department")
    it_department.add(backend_team)
    it_department.add(frontend_team)
    it_department.add(erin)

    finance_department = Department("Finance Department")
    finance_department.add(dave)

    #root
    company = Department("ACME Corp")
    company.add(it_department)
    company.add(finance_department)

    #uniform treatment of leaf, team, department and whole company
    for node in (alice, frontend_team, it_department, company):
        print(f"Total salary of {node.name}: {node.getTotalSalary():,.2f}")

    print("\n--- Assign a task to a single employee ---")
    alice.doOperation("Fix login bug")

    print("\n--- Assign a task to a team ---")
    frontend_team.doOperation("Redesign dashboard")

    print("\n--- Assign a task to the whole company ---")
    company.doOperation("Prepare year-end report")
