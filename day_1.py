# print("My name is Ujjwal Shrestha.")
import dis  #to see byte code of the function 
def chai(n):
    print(n)

chai("lemon tea")

def location(n):
    print(n)

dis.dis(location)
dis.dis(chai)