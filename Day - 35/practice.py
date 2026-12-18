# ''' Banking System (calculate intrest)
# Payment gateway (make payment)
# area calci (calcualte areas)
# notification system'''


# get the list of even numbers from the function by using the input n

# def list_even_Numbers(n):
#     res=[]
#     for i in range(1,n+1):
#         if i%2==0:
#             res.append(i)
#     return res
# # lis=list_even_Numbers(10)
# # print(lis)
# print(list_even_Numbers(10))

# def list_even(n,lis=[]): # by using default paramaters
#     for i in range(1,n+1):
#         if i%2==0:
#             lis.append(i)
#     return lis
# print(list_even(15))


# def fact(n):
#     if n==1 or n==0:
#         return 1
#     return n*fact(n-1)
# num=int(input())
# factorial=fact(num)
# print(factorial)

# # Return addition of multiple of 3
# def multiple(n):
#     if n==0:
#         return 0
#     # if n%3==0 or n%6==0 or n%9==0:
#     #     return n+multiple(n-1)
#     if n%3==0:
#         return n+multiple(n-1)  
#     return multiple(n-1)
# num=15
# print(multiple(num))

# ## Squares of list using recursion
# def addition_square(lis):
#     if len(lis)==1:
#         return [lis[0]*lis[0]]
#     return [lis[0]*lis[0]] +addition_square(lis[1:])
# num=[1,2,3,4,5,6,7,8,9]
# print(addition_square(num))

# ## To print the sum of values in 2 table like 2*1=2,2*2==4...2*10=20. add like 2+4+6+8..
# # withour any functins,operators...
# # for 2 table 
# print(55*2)
# # for 3 table
# print(55*3)

# def add_list(lis):
#     if len(lis)==1:
#         return lis[0]
#     return lis[0]+add_list(lis[1:])
# lst=[1,2,3,4,5,6,7]
# print(add_list(lst))

## in our name how many vowels and consonents using recursion

# def count_name(str):
#     if len(str)==0:
#         return {"Vowels": 0, "consonents":0}
#     res=count_name(str[1:])
#     if str[0] in "aeiouAEIOU":
#         res["Vowels"]+=1
#     else:
#         res["consonents"]+=1
#     return res
# s="Harshith"
# print(count_name(s))

# class  class_name:
#     def method1(Class_instance):
#         print(Class_instance)
#         print("Method")
#     def method2(class_instance):
#         class_instance.method1()
#     def method3(class_instance,n):
#         class_instance.n=n
#         return n
# ob=class_name()
# print(ob)
# ob.method1
# print()
# ob.method2()
# print()
# #ob.method3()   
# ob.method3(10) 


# class  class_name:
#     def __init__(class_instance,s,cl):
#         class_instance.s=s
#         class_instance.cl=cl
#     def instance_details(class_instance):
#         print(class_instance.s,class_instance.cl,class_instance.n)
#     def method1(Class_instance):
#         print(Class_instance)
#         print("Method")
#     def method2(class_instance):
#         class_instance.method1()
#     def method3(class_instance,n):
#         class_instance.n=n
#         return n
# sub=input()
# c=input()
# ob=class_name(sub,c)
# print()
# print(ob)
# ob.method1
# # print()
# ob.method2()
# print()
# #ob.method3() 
# print(ob.method3(10)) 
# ob.instance_details()

# class emp:
#     def __init__(self,e_id,e_name,proj,sal):
#         self.id=e_id # Public
#         self.name=e_name # Public
#         self._proj=proj # protected
#         self.__sal=sal # private    
#     def emp_details(self):
#         print(self.id,self.name,self._proj,self.__sal)
#     def emp_salary(self):
#         print(self.__sal)
# Name=input("Enter Employee name:")
# id=int(input("Enter Id:"))
# project=input("Enter Project name:")
# salary=float(input("Enter your salary:"))
# emp1=emp(Name,id,project,salary)
# emp1.emp_details()
# emp1.emp_salary()
# emp1.name

# ##  Tables of n
# n=int(input())
# for i in range(1,11):
#     print(f" {n} * {i}  = {n*i}")

# ## nums[10,5,6,-7,-5,2,-4,6] 
# # find the index of first negative num
# ## count no of negative and non negative numvers
# ## find the negative number from last

# nums=[10,5,6,-7,-5,2,-4,6]
# pos=0
# Neg=0
# for i in range(len(nums)):
#     if nums[i]<0:
#         print(i)
#         print(nums[i])
#         print()
#         break
# for i in range(len(nums)):
#     if nums[i]>0:
#         pos+=1
#     else:
#         Neg+=1
# print(pos)
# print(Neg)
# print()
# for i in range(len(nums)-1,-1,-1):
#     if nums[i]<0:
#         print(i-len(nums))
#         print(nums[i])
#         break

# Extract all numbers from sentence
# check whether a username contains only letters and numbers
# find all words starting with Capitlal or not
# find all emails from the text

# 1	Reverse a string	High done
# 2	Check palindrome	High done
# 3	Find second-largest element	Very high done
# 4	Move zeros to end	Very high
# 5	Reverse an array	High
# 6	Rotate an array	Very high
# 7	Find duplicate elements	High
# 8	Find missing number	High
# 9	Character frequency	High
# 10	Longest common prefix	Very high
# 11	Binary search	Very high
# 12	Equal alphabet sum of two halves

# Reverse a String 
# s=input()
# print(s[::-1])

# Check palindrome
# n=input()
# res=n[::-1]
# if res==n:
#     print("Palindrome")
# else:
#     print("not a palindrome")

# Second largest element
# n=int(input())
# lis=map(int,input().split())
# f=float("-inf")
# s=float("-inf")
# for i in lis:
#     if i>f:
#         s=f
#         f=i
#     elif i>s and i!=f:
#         s=i
# print(s)
# print(f)

# find largest element

# n=int(input())
# lis=list(map(int,input().split()))
# f=lis[0]
# for i in lis:
#     if i>f:
#         f=i
# print(f)

# moving all zeros to end
# m=int(input())
# lis=list(map(int,input().split()))
# lst=[]
# zero=0
# for i in lis:
#     if i!=0:
#         lst.append(i)
#     else:
#         zero+=1
# for i in range(zero):
#     lst.append(0)
# print(lst)

# # Rotating an array
# n=int(input())
# lis=list(map(int,input().split()))
# m=int(input())
# l=lis[0]
# lst=[]
# for i in range(len(lis)-1,-1,-1):
#     if i>l:
#         lst.append(i)
    
# # find the duplicate elements
# n=int(input())
# m=map(int,input().split())
# lis=[]
# for i in m:
#     if i not in lis:
#         lis.append(i)
#     else:
#         print(i)

# # find the missing number
# n=int(input())
# m=list(map(int,input().split()))
# for i in range(min(m),max(m)+1):
#     if i not in m:
#         print(i)

# Find Character frequency
# def character():
#     s=input()
#     d={}
#     for i in s:
#         if i not in d:
#             d[i]=1
#         else:
#             d[i]+=1
#     return d
# print(character())

# # Longest common prefix

# n=int(input())
# s=input().split()
# res=""
# for i in range(len(s[0])):
#     if s[0][i]==s[1][i]==s[2][i]:
#         res+=s[0][i]
#     else:
#         break
# print(res if res else -1) 

#Linear search
# n=int(input())
# lis=list(map(int,input().split()))
# tar=int(input())
# for i in range(len(lis)):
#     if tar==lis[i]:
#         print(i)
    

#Binary Search
# n=int(input())
# s=list(map(int,input().split()))
# tar=int(input())
# low=0
# high=len(s)-1
# while low<=high:
#     mid=(low+high)//2
#     if s[mid]==tar:
#         print(mid)
#         break
#     elif s[mid]<tar:
#         low=mid+1
#     else:
#         high=mid-1
    
