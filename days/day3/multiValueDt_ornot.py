a = eval(input("enter your value : "))

if type(a) in [list,str,dict,tuple]:
    print(f'{a} is a multivalue datatype')
