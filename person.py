class Person(object):
    def __init__ (self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print(self.name)
        print(self.idnumber)

class Employee(Person):
    def __init__ (self, name, idnumber, salary, job):
        self.salary = salary
        self.job = job
        Person.__init__(self, name, idnumber)

n = Employee ("Nikhitha", 1001369, 275000, "Manager")
n.display()
