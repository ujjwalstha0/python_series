# def addi(a, b):
#     c= a * b
#     print(c)
#     return c
# print(addi(5, 'bbbb'))
 
# # to return area and circumference of circle

# def area_circum(r):
#     area=3.14*r**2
# #     circum=2*3.14*r
# #     return area, circum
# # print(area_circum(5))
# # import decimal
# # a=area_circum(5)
# # area,c=area_circum(5)
# # print(decimal.Decimal(area).quantize(decimal.Decimal('0.00')))
# # # i only want to print 2 decimal places of area and circumference so i used decimal module to print 2 decimal places of area and circumference

# # print(decimal.Decimal(c).quantize(decimal.Decimal('0.00')))
# # print(a)
# # print(type(a))

# # #lamda function is a small anonymous function
# # #it can take any number of arguments but can only have one expression

# # cube=lambda x: x**3 #lambda arguments : expression
# # print(cube(5)) #it will print 125 as cube of 5 is 125

# # # multiple arguments in function 
# def sum(*args):
#     total=0
#     for i in args:
#         total+=i
#     return total
# print(sum(1,2,3,4,5)) #it will print 15 as sum of 1,2,3,4,5 is 15
# print(sum(1,2,3,4,5,6,7,8,9,10))


# generator function 
#return multiple values using yeild keys
def genfun(n):
    for i in range(1,n):
        yield i*i
for i in genfun(10):
    print(i)
#it will print <generator object genfun at 0x000001F9D8C8B0D0> as it is a generator object