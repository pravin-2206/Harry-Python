class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0
        self.set_marks(marks)

    def display(self):
        print(f'Student roll no: {self.roll_no}')
        print(f'Student name: {self.name}')
        print(f'Student Marks: {self.__marks}')

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter with Exception Handling
    def set_marks(self, marks):
        try:
            marks = int(marks)

            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100")

            self.__marks = marks

        except ValueError:
            print("Invalid Marks:")

        finally:
            print("Done")


s = Student(21, 'Om', 715)

s.display()

print("Getter:", s.get_marks())

s.set_marks(89)

s.display()