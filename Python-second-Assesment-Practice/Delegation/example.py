class Printer:
        def print(self):
                print("Print Document")
                
class computer:
        def __init__(self):
                self.print=Printer()
                
        def print_file(self):
                self.print.print()
                
c=computer()
c.print_file()