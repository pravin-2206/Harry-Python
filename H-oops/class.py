# Class : - class is blueprint or a templates.  eg Form for an exam that contains name,age and elective and father name etc

# Oblect : -- Object is specific instace created from  the template (class) eg from which contains the data for pravin



class Student:
        def get_info(self):
                self.name='Pravin'
                self.age=21
                self.father_name='Pandurang'
                
        def display(self):
                print("Student Details:")
                print(f"\nName of Student: {self.name}\n Age : {self.age}\n Father Name: {self.father_name}")
                
s=Student()
s.get_info()
s.display()