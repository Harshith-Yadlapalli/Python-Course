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

## To print the sum of values in 2 table like 2*1=2,2*2==4...2*10=20. add like 2+4+6+8..
# withour any functins,operators...
# for 2 table 
print(55*2)
# for 3 table
print(55*3)
