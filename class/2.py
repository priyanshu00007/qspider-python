# # types of methods
# # there are 3 types of methods
# # class method
# # object method
# # static method
# # -> class method : the methods which are used to access and modify class members are called as class methods
# # @classmethod 
# # def name(ds,args):
# # @classmethod 
# # def name(ds,args):
# # obj = name(val)

# # ->object method : the methods which are used to access and modify object members are called as object method
# #-> passing self as first parameters is mandatory . it will object address by default
# # def method(self):
#     # print(args)
# # def a(self.row):
# #  self.var() = new


# class Qspider:
#     BRANCH="AHMEDABAD"
#     no_of_classes=20
#     timming="10 to 8"

#     def members(self,name,course,degree):
#         self.NAME = name
#         self.COURSE = course
#         self.DEGREE = degree

#     @classmethod
#     def display(cls):
#         print(cls.BRANCH,cls.no_of_classes,cls.timming)
#     @classmethod
#     def change(cls,new_timming):
#         cls.timming  = new_timming
#     # dipslay and change obj values
#     def dipslay(self):
#         print(self.NAME,self.BRANCH,self.COURSE,self.DEGREE)
#     def change_course(self,new_course):
#         self.COURSE = new_course


# s1 = Qspider()
# s1.members("yashraj","Python full stack","Btech")
# # print(s1.NAME,s1.COURSE,s1.DEGREE)
# # Qspider.display()
# # Qspider.change("10 to 5")
# # Qspider.display()
# s1.display()
# # if need to change no of classes will create new class method


#create a class bank which consists of bank name , branch , branch manager and create 3 objects which consists of customer name , 
# mail id  , contact no and balance as object members also implement 2 class methods and 3 onject methods for the example 

class BANK:
    BANK_NAME = "SBI"
    BRANCH = "KANKARIYA"
    BRANCH_MANAGER = "MR X"

    def __init__(self,cust_name,mail_id,contact_no,balance):
        self.CUSTOMER_NAME = cust_name
        self.MAIL_ID = mail_id
        self.CONTACT_NO = contact_no
        self.BALANCE = balance
    
    @classmethod
    def dipslay(cls):
        print(cls.BANK_NAME,cls.BRANCH,cls.BRANCH_MANAGER)

    @classmethod
    def change_bank_name(cls,New_name):
        cls.BANK_NAME = New_name

    def dipslay1(self):
        print(self.CUSTOMER_NAME,self.MAIL_ID,self.CONTACT_NO,self.BALANCE)

    def chage_mail_id(self,new_mail_id):
        self.MAIL_ID = new_mail_id
        
    def change_balance(self,new_balance):
        self.BALANCE = new_balance

s1 = BANK("priyanshu",'priyanshu@gmail.com',"9745785621",200000)
BANK.dipslay()
BANK.change_bank_name("BOB")
BANK.dipslay()
s1.dipslay1()
s1.chage_mail_id("this@gmail.com")
s1.change_balance(23500000)
s1.dipslay1()