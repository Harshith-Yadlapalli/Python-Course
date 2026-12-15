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

def list_even(n,lis=[]): # by using default paramaters
    for i in range(1,n+1):
        if i%2==0:
            lis.append(i)
    return lis
print(list_even(15))


