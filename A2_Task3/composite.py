from abc import ABC, abstractmethod
class OrganizationComponent(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def getTotalSalary(self):
        pass

    @abstractmethod
    def doOperation(self, task):
        pass

    @abstractmethod
    def show(self, level=0):
        pass


class Employee(OrganizationComponent):
    #leaf

    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def getTotalSalary(self):
        return self.salary

    def doOperation(self, task):
        print(f"{self.name} does task: {task}")

    def show(self, level=0):
        print("    " * level + f"{self.name} ({self.salary})")


class Department(OrganizationComponent):
    #composite structural design

    def __init__(self, name):
        super().__init__(name)
        self.children = []

    def add(self, component):
        self.children.append(component)

    def remove(self, component):
        self.children.remove(component)

    def getTotalSalary(self):
        return sum(child.getTotalSalary() for child in self.children)

    def doOperation(self, task):
        for child in self.children:
            child.doOperation(task)

    def show(self, level=0):
        print("    " * level + f"{self.name} [total: {self.getTotalSalary()}]")
        for child in self.children:
            child.show(level + 1)


if __name__ == "__main__":
    alice = Employee("Alice", 5000)
    bob = Employee("Bob", 4500)
    carol = Employee("Carol", 4000)
    john = Employee("John", 6000)
    jake = Employee("Jake", 4000)

    dev_team = Department("Dev Team")
    dev_team.add(alice)
    dev_team.add(bob)
    dev_team.add(john)

    hr = Department("HR")
    hr.add(carol)
    hr.add(jake)

    company = Department("Company")
    company.add(dev_team)
    company.add(hr)

    company.show()

    print("\nTotal salaries:")
    print("Alice: $", alice.getTotalSalary())
    print("Dev Team: $", dev_team.getTotalSalary())
    print("Company: $", company.getTotalSalary())

    print("\nTask for one employee:")
    alice.doOperation("Fix bug")

    print("\nTask for Dev team:")
    dev_team.doOperation("Write tests")

    print("\nTask for HR team:")
    hr.doOperation("Do payroll")

    print("\nTask for the whole company:")
    company.doOperation("Attend meeting")