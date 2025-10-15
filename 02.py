class Employee:
    def __init__(self, name, salary):
       self.name = name        # public
       self.__salary = salary  # private
       
    def show_salary(self):
        print("Salary:", self.__salary)

emp = Employee("Jhon",20000)
print(emp.name)       
emp.show_salary()
# print(emp:.__salary)
