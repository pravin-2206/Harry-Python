class Addition:
        def __init__(self,name):
                # self.a=a
                # self.real=r
                # self.imaginary=i
                self.name=name
                
                
                
        # def __add__(self, other):
        #         return  self.a + other.a
        
        # def __add__(self, other):
        #         return f"{self.real +other.real}+{self.imaginary+self.imaginary}i"
        
        def __add__(self,other):
                return f"{self.name}+{other.name}"
                
# a=Addition(10)
# b=Addition(20)
# c=Addition(1,4)
# d=Addition(1,4)

# print(a+b)

# print(c+d)

n=Addition("Pravin")
n2=Addition("Nangare")

print(n+n2)