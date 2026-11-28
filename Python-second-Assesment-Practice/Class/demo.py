class Student:
        def __init__(self,roll,name):
                self.roll=roll
                self.name=name
                
        def display(self):
                print(f'Name of Student: {self.name}')
                print(f'Roll Number of Student: {self.roll}')
                
s=Student(26,'Pravin')
s.display()