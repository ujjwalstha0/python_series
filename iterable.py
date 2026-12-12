# # f=open('loops.py')
# # print(f.readline())
# # print(f.readline())
# # print(f.readline())
# # print(f.readline())
# # print(f.__next__())
# # f.close()

# from sqlalchemy import true


# # for i in open('loops.py'):
# #     print(i)
# f=open('loops.py')
# f=iter(f)
# print(f.__next__())
# while true:
#     line=f.readline()
#     if not line:
#         break
#     print(line)
# # f.close()

# mylist=[1,2,3,4,5]
# i=iter(mylist)
# print(i)
# print(i.__next__())
# print(i.__next__())


# d={"one":"ujjwal","two":"shrestha","three":"aayush"}
# for i, j in d.items():
#     print(i,j) #it will print key of dictionary
# a=iter(d)
# print(a)
# print(a.__next__())  

range1=range(1,10)
ra=iter(range1)
print(ra.__next__()) #it will print 1
print(next(ra))

