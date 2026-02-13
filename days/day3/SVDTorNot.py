# # #! WAP to check if the given data is SVDT or not
# # This Python code is designed to check whether given data is a Single Value Data Type (SVDT) or Multi Value Data Type (MVDT). Let me break it down:
# import ast

# try:
#     data = ast.literal_eval(input('ENTER DATA:'))
#     if type(data) in [list,str,tuple,set,dict]:
#         print(f'{data} is a Multi Value Data Type')
#     else:
#         print(f'{data} is a single Value Data Type')
# except:
#     data = input("enter Data")
#     print(f"{data} is a multi Values data" )    