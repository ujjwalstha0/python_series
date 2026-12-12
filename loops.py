# # numbers=[1,-2,3,-4,5]
# # for i in numbers:
# #     if i<0:
# #         print(f"{i} is negative number" )
# #     else:
# #         print(f"{i} is positive number")
        
# n=10 
# sum =0
# for i in range(1,n+1):
#     if i%2==0:
#         sum=sum+i
#         print(sum)
# print(f"sum of even number form 1 to {n} is {sum}")



# for i in range(1,11,1):
#     print("multiplication of : ", i)
#     for j in range(1,11,1):
#         print(i*j)
    
string="Sumi Jha"
n=len(string)
print(n)
revstr= ""
k=-1
for i in string:

    print(string[k])
    revstr = revstr + string[k]
    print(revstr)
    k=k-1
    
n=3
fact=1
for i in range(1,n+1):
    fact=fact*i
print(f"factorial of {n} is {fact}")

