class Employee:
        company="Assus" # this is class attribute 
        def __init__(self,name,salary,bond,company):
                self.name=name
                self.salary=salary
                self.bond=bond
                self.company=company
                
        def get_info(self):
                print(f"The Name of employee is {self.name} and salary is {self.salary} the bond is for {self.bond} years")
                
e=Employee('Ramesh',30000,2,'Amazon')

e.get_info()
print(e.company) # it will always print instance attribute 

print(Employee.company) # this will always print the  class attribute 

e2=Employee("Rani",25000,5,'tesla')
e2.get_info()

# object introspection
print(dir(e)) # show the all dunder methods 