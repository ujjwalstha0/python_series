# # datatypes
# # number: 1234, 3.15,3+4j
# # string: "hello", 'hello', """hello""", '''hello'''
# # list: [1,2,3], ["a","b","c"], [1,"a",2,"b"]
# # tuple: (1,2,3), ("a","b","c"), (1,"a",2,"b")
# # set: {1,2,3}, {"a","b","c"}, {1,"a",2,"b"}
# # dictionary: {"a":1, "b":2, "c":3}, {"name":"Alice", "age":30}
# # boolean: True, False
# # none: None
# # function module classes
# # advanced :decorators , generator, iteration
# # metaprogramming

# username="ujjwal shrestha"
# print(username)
# # print(username[0])
# # print(username[-1])
# # print(len(username))
# # print(username[1:15:2]) #this is slicing [start:stop:step]
# # # username[0]="U" #string is immutable
# # username="nepali babu" #this is possible as username is pointing to nepali babu not chaging value of previous string 
# print("".join(username)) #it will print u, j, j, w, a, l,  , s, h, r, e, s, t, h, a
# # # list is mutable and written in sqaure brackets
# mylist=[1,2,3,4,5,"ujjwalshta",2.14]
# len(mylist)

# #dictonary is immutable and written in curly brackets
# myd={'one':'lemon','two':'ginger','three':'greentea'}
# print(myd)
# print(myd['one'])

# # tuple is immutable and written in round bracket 
# mytuple=(1,2,3,4,5,"ujjwalsha",2.34)
# print(mytuple)
# m=mytuple
# print(m)
# print(m is mytuple) #it will print True as both m and mytuple are pointing to same tuple in memory
# #mytuple[0]=100 #tuple is immutable so changing value of mytuple will not change value of m as both are pointing to same tuple
# mytuple=(100,2,3,4,5,"ujjwalsha",2.34) #this is possible as mytuple is pointing to new tuple not chaging value of previous tuple
# print(mytuple) 
# print(m) #it will print previous value of mytuple as m is pointing to previous tuple not new tuple
# print(m is mytuple) #it will print False as both m and mytuple are pointing to different tuple in memory


# n=[1,2,3,4,5,6,7,8,9]
# m=n
# print(m)
# print(n)
# n[0]=100 # list is mutable so changing value of n will also change value of m as both are pointing to same list
# print(m) #it will print new value of n as m is pointing to same list as n
# print(n)
# print(m is n) #it will print True as both m and n are pointing to same list in memory
 
# #note in mutable data types like list, set, dictionary, array, bytearray changing value of one variable will also change value of other variable as both are pointing to same object in memory
# #note in immutable data types like string, tuple, frozenset, bytes, integer, floatingpoints number, boolean, frozen set changing value of one variable will not change value of other variable as both are pointing to different object in memory if value is changed
# #in inmmutable both vaiables are pointing to same object in memory if value is not changed but when value is changed then both variables are pointing to different object in memory
# #but in mutable both variables are pointing to same object in memory even if value is changed

# set1={1,2,3,4,5}
# set2={4,34,5,6,7}
# print(set1 & set2) #it will print {4,5} as it is intersection of set1 and set2
# print(set1 | set2) #it will print {1,2,3,4,5,6,7,34} as it is union of set1 and set2
# print(set1 - set2) #it will print {1,2,3} as it is difference of set1 and set2
# print(set2 - set1) #it will print {6,7,34} as it is difference of set2 and set1
  
# name=["ujjwal","shrestha","aayush","shrestha"]
# print(" ".join(name))


# name = "ujjwal shrestha aayush shrestha"
# for i in name:
#     print(i)
    
# said="he said \"hello\""
# print(said) #it will give error as it is not valid string

# chaidict ={"name":"ujjwal","age":22,"address":"kathmandu"}
# print(chaidict) #it will print {'name': 'ujjwal', 'age': 22, 'address': 'kathmandu'}
# for i in chaidict:
#     print(i) #it will print name, age, address
#     print(chaidict[i]) #it will print ujjwal, 22, kathmandu
#     print(f"{i}: {chaidict[i]}")
    
# for i,j in chaidict.items():
#     print(i,j)
    
dict={ "detail": {"Name": "ujjwal", "age": 22, "address": "kathmandu"}, "touch": {"phone": "1234567890", "email": "ujjwal@example.com"}    }
    
# print(dict)
# print(dict["detail"]["Name"],dict["touch"]["email"]) #it will print ujjwal
for i,j in dict.items():
    for k,l in j.items():
        print(k,l)
    print(i,j)
    