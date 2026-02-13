# using init and function
# class Qspider:
#     BRANCH="ahb"
#     no_of_classes=20
#     timming="10 to 8"

# def members(objname,name,course,degree):
#     objname.NAME = name
#     objname.COURSE = course
#     objname.DEGREE = degree

# s1 = Qspider
# members(s1,"yashraj","Python full stack","Btech")
# print(s1.NAME,s1.COURSE,s1.DEGREE)


# using init and method

# class Qspider:
#     Branch="ahb"
#     no_of_classes=20
#     timming="10 to 8"

#     def __init__(self,name,degree,course):
#         self.NAME = name
#         self.DEGREE = degree
#         self.COURSE = course

# s1 = Qspider('Yashraj','Btech','Python fullstack') 
# print(s1.NAME,s1.COURSE,s1.DEGREE)

#   method vs function
# method : defined inside class
# function : defined outside the class 

## constructor / __init__ method
# it is used to initialize the obj methods
# there is no need to call init method it will get called by default during creation of object
# passing self as first argument is mandatory no need to pass value for self as self -> stores the object's address

# class name:
    #branch=""
    # def __init__(self,var1,var2,...):
        # self.var1 = var1
        # self.var2 = var2
        # ...  
# ojb = name(var1,var2,....)

#create a class car which consists of 2 class members ,3 objects and each one consists of 3 object members

# class car:
#     no_of_cars=30
#     BrandName="maruti"
#     Brandlogo="m"

#     def __init__(self,model,colour,seater):
#         self.MODEL = model
#         self.COLOUR = colour
#         self.SEATER = seater
# c1 = car("Swift","Silver Metallic",5)
# c2 = car("Brezza","Pearl White",7)
# c3 = car("Baleno","Fiery Red",4)
# print("name | colour | seater ")
# print(c1.MODEL,c1.COLOUR,c1.SEATER)
# print(c2.MODEL,c2.COLOUR,c2.SEATER)
# print(c3.MODEL,c3.COLOUR,c3.SEATER)