## Sum of all elements
# n=int(input())
# lis=list(map(int,input().split()))
# sum=0
# for i in range(n):
#     sum+=lis[i]
# print(sum)

## Find the largest element
# n=int(input())
# lis=list(map(int,input().split()))
# l=lis[0]
# for i in range(n):
#     if l<lis[i]:
#         l=lis[i]
# print(l)

## Find smallest element
# n=int(input())
# lis=list(map(int,input().split()))
# l=lis[0]
# for i in range(n):
#     if l>lis[i]:
#         l=lis[i]
# print(l)

## Count even and odd numbers
# n=int(input())
# lis=list(map(int,input().split()))
# cnt1=0
# cnt2=0
# for i in range(n):
#     if lis[i]%2==0:
#         cnt1+=1
#     else:
#         cnt2+=1
# print("Even:",cnt1)
# print("Odd:",cnt2)

## Reverse a list
# n=int(input())
# lis=list(map(int,input().split()))
# # rev=[]
# # for i in range(n):
# #     rev=lis[::-1]
# # print(rev)
# lis.reverse()
# print(lis)

# # Second largest element

# n=int(input())
# lis=list(map(int,input().split()))
# l=lis[0]
# s=0
# for i in range(n):
#     if lis[i]>l:
#         s=l
#         l=lis[i]
# print(l)
# print(s)

## Count positive, negative and zero
# n=int(input())
# lis=list(map(int,input().split()))
# p=0
# ne=0
# z=0
# for i in range(n):
#     if lis[i]>1 and lis[i]!=0:
#         p+=1
#     elif lis[i]<1 and lis[i]!=0:
#         ne+=1
#     else:
#         z+=1
# print(p)
# print(ne)
# print(z)

# ## Remove duplicates
# n=int(input())
# lis=list(map(int,input().split()))
# # print(set(lis))
# res=[]
# for i in range(n):
#     if lis[i] not in res:
#         res.append(lis[i])
# print(res)

## Find duplicate elements
# n=int(input())
# lis=list(map(int,input().split()))
# res=[]
# for i in range(n):
#     if lis[i] in lis[i+1:]:
#         if lis[i] not in res:
#             res.append(lis[i])
# print(res)

