class Addition:
        def __init__(self,a):
                self.a=a
                
        def __add__(self, other):
                return  self.a + other.a
                
a=Addition(10)
b=Addition(20)

print(a+b)