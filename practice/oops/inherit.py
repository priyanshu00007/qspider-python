# single level inheritance
# class calculate:
#     def sum(self,a,b):
#         return a + b
    
# class number(calculate):
#     pass
# obj = number()
# print(obj.sum(3,5))


# multilevel inheritance
class first:
    def __init__(self):
        self.greet = "hello"
class second:
    def __init__(self):
        self.name = "this"

class child:
    def __init__(self):
        first.__init__(self)
        second.__init__(self)
    def com(self):
        print(self.greet,self.name)
        print(  "welcome to this place")

obj = child()
print(obj.com())