
# ###### Using Instance Attributes
# class calci:
#     def __init__(self, x,y):
#         self.x=x
#         self.y=y
#     def add(self):
#         return self.x+self.y
#     def sub(self):
#         return abs(self.x-self.y) # abs means it prints an absolute value
#     def mul(self):
#         return self.x*self.y
#     def div(self):
#         if self.y==0:
#             print("Zero divisin Error")
#         else:
#             return self.x/self.y
# c=calci(13,27)
# a=c.add()
# s=c.sub()
# m=c.mul()
# d=c.div()

# print(a,s,m,d)


# ###### Class Attributes

# class Calci2:
#     x=13
#     y=27
#     def add(self):
#         print(Calci2.x+Calci2.y)
#     def sub(self):
#         print(abs(Calci2.x-Calci2.y))
#     def mul(self):
#         print(Calci2.x*Calci2.y)
#     def div(self):
#         if Calci2.y!=0:
#             print(Calci2.x/Calci2.y)
#         else:
#             print("Zero division error")
# c1=Calci2()
# c1.add()
# c1.sub()
# c1.mul()
# c1.div() 


### Global Attributes

x=13
y=27
class calci3:
    def add(self):
        print(x+y)
    def sub(self):
        print(abs(x-y))
    def mul(self):
        print(x*y)
    def div(self):
        try :
            print(x/y)
        except:
            print("Zero division Error")
c3=calci3()
c3.add()
c3.sub()
c3.mul()
c3.div()


