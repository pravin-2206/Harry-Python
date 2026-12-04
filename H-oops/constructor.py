class Employee:
        def __init__(self,name,salary,bond):
                self.name=name
                self.salary=salary
                self.bond=bond
                
        def get_info(self):
                print(f"The Name of employee is {self.name} and salary is {self.salary} the bond is for {self.bond} years")
                
e=Employee('Ramesh',30000,2)

e.get_info()

e2=Employee("Rani",25000,5)
e2.get_info()