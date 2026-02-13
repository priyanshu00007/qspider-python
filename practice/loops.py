# i = 10
# while (i != 0):
#     print(i)
#     i-=1

# for i in range(1,10):
#     print(i)
# range(start,end,step)

#zip
# a = [1,2,3,4,5,6]
# b = [2,5,6,4,7,8]
# c = list(zip(a,b))
# print(c)

# list1 = [1, 2, 3]
# list2 = ['a', 'b', 'c']
# list3 = ['x', 'y', 'z']

# zipped_list = list(zip(list1, list2, list3))
# print(zipped_list)  

# list1 = [1, 2, 3]
# list2 = ['a', 'b', 'c']
# for list1,list2 in zip(list1,list2):
#     print(f'{list1} -> {list2}')

# enumerate(iterable=1,start=0)


# def convert_up(s,out):
#         for i in s: 
#             if 'a' <= i <= 'z':
#                 out += chr(ord(i)-32)
#             else:
#                 out +=i
#         return out 
# print(convert_up(input('enter your string'),''))


#*args -> for handling non keyward arguments when we dont know 
# how many agruments will be there 

# def add(*args):
#      return sum(args)
# print(add(1,2,3,4,5,6,7,8,9))

# def greet(**kwargs):
#     name = kwargs.get('name')
#     age = kwargs.get('age')
#     print(f'Hello {name} , your age is {age}')
# print(greet(name="priyanshu",age=30))

#**kwargs -> for handling keywards args but we dont know how 
# many will be there
