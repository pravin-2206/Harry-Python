class Student:
        def __init__(self,roll,name):
                self.__roll=roll
                self.__name=name
                
        def display(self):
                print(f'Name of Student: {self.__name}')
                print(f'Roll Number of Student: {self.__roll}')
                
        def get_roll(self):
                return self.__roll
        
        def get_name(self):
                return self.__name
        
        
        def set_roll(self,roll):
                self.__roll=roll
        
        def set_name(self,name):
                 self.__name=name
                
        def display(self):
                print(f'Name of Student: {self.__name}')
                print(f'Roll Number of Student: {self.__roll}')
        
                
s=Student(26,'Pravin')
s.display()

s.set_name('ram')
s.set_roll(21)
s.display()

s.get_name()
s.get_roll
s.display()