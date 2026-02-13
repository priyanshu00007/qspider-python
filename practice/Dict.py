# print("dictionary")

#dic literal
# person = {'name':'priyanshu',"age":30}

# dic contructor
# person = dict([("name","john"),("age",30)])
# print(person)

# dic fromkeys
# colour = ['red','green','yellow','red','yellow']
# unique_colors = dict.fromkeys(colour)
# print(unique_colors)

# Dictionary Operations

# 2 ways of accessing value

# indexing :  we can see output
# person = {"name":"priyanshu","age":30,"branch":"cse"}
# print(person["name"])

#key-pair access
# person = {"name":"priyanshu","age":30,"branch":"cse"}
# print(person.get("name"))

# insert 
# dict[key] = value
# person = {"name":"priyanshu","age":30,"branch":"cse"}
# person["degree"] = "Btech"
# print(person)

#delete
# person = {'name': 'priyanshu', 'age': 30, 'branch': 'cse', 'degree': 'Btech'}
# del person["degree"]
# print(person)

#methods
#key function
# person = {'name': 'priyanshu', 'age': 30, 'branch': 'cse', 'degree': 'Btech'}
# for key in person.keys():
#     print(key)


#values
# person = {'name': 'priyanshu', 'age': 30, 'branch': 'cse', 'degree': 'Btech'}
# for value in person.values():
#     print(value)

#items
# person = {'name': 'priyanshu', 'age': 30, 'branch': 'cse', 'degree': 'Btech'}
# for item in person.items():
#     print(item)

# person = {'name': 'priyanshu', 'age': 30, 'branch': 'cse', 'degree': 'Btech'}
# person.clear()
# print(person)

# function

#get()
person = {'name': 'priyanshu', 'age': 30, 'branch': 'cse', 'degree': 'Btech'}
# print(person.get("name"))

#pop(): remove specific value
# person.pop("name") 
# print(person)

#pop-item() : remove last value
# print(person.popitem())
# print(person.popitem())

#Iteration
# for name,age in person.items():
#     print (f'{name} and {age }')

# enumerate
# for index,name in enumerate(person.keys()):
#     print(f'key {index+1} : {name}')


# person.update({"degree":"mca"})
# print(person)

# person.pop("degree")


