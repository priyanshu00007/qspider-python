# set :Sets are unordered collections of unique values. and add values in sorted order

#literal:
# numbers : {1,2,3,4,5,6}
# constructor
# numbers = {[1,2,3,4,5,6]}

# operationsn
# union
# set1 = {1,2,3}
# set2 = {4,5,6}
# print(set1|set2)

#intersection
# set1 = {1,2,3}
# set2 = {4,5,6,1,2,3}
# print(set1 & set2)

# difference
# set1 = {1,2,3}
# set2 = {4,5,6}
# print(set1 - set2)
# s = set1.difference(set2)
# print(s)

# symmatric difference  ( remove same values )
# set1 = {1,2,3}
# set2 = {3,4,5}
# print(set1 ^ set2)

# Set Methods
# add
# set = {1,2,3,4,6}
# set.add(5)
# print(set)  

# remove :  removes a value from the set if it exists
# numbers = {1,2,3,4,5,6}
# numbers.remove(2)
# print(numbers)

# discard :  removes a value from the set if it exists without raising an error
# numbers = {1,2,3,4,5,6}
# # numbers.discard(5)
# print(numbers)

#pop from front
# number ={1,2,3,4,5,6}
# number.pop()
# print(number)

# set funtions
#len
# set={1,2,3,4,5,6}
# length = len(set)
# print(length)

#issubset : value present in setA
# set = {1,2,3,4,5}
# set2 = {2,3,4,5,6}
# print(set.issubset(set2))

# disjoint : checks if the set has no elements in common with another set
# set = {1,2,3,4,5}
# set2 = {2,3,4,5,6}
# print(set.isdisjoint(set2))

# for value iteration in set: returns each value in the set

# set1 = {1,2,3,4,5}
# for set in set1:
#     print(set)

# enumeration : returns an iterator that produces tuples containing the index and value of each item in the set
# numbers = {1,2,3,4,5}
# for index,numbers in enumerate(numbers):
#     print(f'{index} in {numbers}')

# set = {"this","those","how"}
# # set.discard("any") --  will not snd error
# # set.remove("any") -- send error
# print(set)


