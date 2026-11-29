class Bank:
        def __init__(self,id,name,ph_no):
                self.id=id
                self.name=name
                self.ph_no=ph_no
                
        def display(self):
                print(f"Id of employee: {self.id}")
                print(f"Name of Employee: {self.name}")
                print(f"Phone Number Of customer: {self.ph_no}")
                
class Branch(Bank):
        def __init__(self,id,name,ph_no,branch_name):                
                super().__init__(id,name,ph_no)
                self.branch_name=branch_name
        
        def display_branch(self):
                print(f'Branch name:{self.id}')
                print(f'Branch name:{self.name}')
                print(f'Branch name:{self.ph_no}')
                print(f'Branch name:{self.branch_name}')
                  
                

# b=Bank(1,'pravin',21333).
# b.display()

b=Branch(1,'Pravin',689,'Pune')
b.display()
print()
b=Branch(2,'Ram',9809761689,'Pune')
b.display_branch()

                