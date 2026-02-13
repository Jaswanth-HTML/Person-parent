class person(object):
    def __init__(self, name, idNumber):
        self.name = name
        self.idNumber = idNumber
    def display(self):
        print(self.name,self.idNumber)

class Employee(person):
    def __init__(self, name, idNumber, salary, post):
        self.salary = salary
        self.post = post

        person.__init__(self, name, idNumber)

a = Employee("Rahul", 1234567, 200000000000000000, "Intern")

a.display()