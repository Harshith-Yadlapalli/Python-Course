import numpy as np
# arr=np.array([13,27,8,10,4]) # 1D array
# print(arr)
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(type(arr))
# print()

# arr2=np.array([[1,2,3], # 2D array
#               [4,5,6]])
# print(arr2.size)
# print(arr2.ndim)
# print(arr2.shape)

# arr3=np.array([[1,2,3], # 3D array
#               [4,5,6],
#               [7,8,9]])
# print(arr3.size)
# print(arr3.ndim)
# print(arr3.shape)
# print(arr3.dtype)


# n=np.array([13,27,10,4])
# print(n)
# print(type(n))

# arr = np.array([-1, 0, 1])
# newarr = arr.astype(bool)
# print(newarr)

# arr = np.array([[1, 2, 3], [4, 5, 6]])
# # newarr = arr.reshape(6)
# # print(type(newarr))
# # print(newarr)
# # print(arr+5)
# # print(arr.reshape(6))
# print(arr.ndim)

# arr = np.array(['a', 'b', 'c'])
# for x in arr:
#   print('Hello ' + x)

# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])
# for x in np.nditer(arr[::2]):
#   print(x)

# arr = np.array([1, 2, 3, 4, 5, 6])
# newarr = np.array_split(arr, 3)
# print(newarr)

# arr = np.array([15, 38, 41, 46])
# x = np.where(arr%2 == 1)
# print(x)

# create a 3*3 matrix and calculate the sum of each row

# arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
# arr2=[int(row.sum()) for row in arr]
# print(arr2)

# # find max and min without using max() and min()
# max=arr[0][0]
# min=arr[0][0]
# for row in range(len(arr)):
#     for col in range(len(arr[row])):
#         if arr[row][col]>max:
#             max=arr[row][col]
#         else:
#             min=arr[row][col]
# print(min)
# print(max)

# replace all negative numbers with zero

# arr=np.array([[1,2,-3],[4,-5,6],[-7,8,9]])
# for row in range(len(arr)):
#     for col in range(len(arr[row])):
#         if arr[row][col]<0:
#             arr[row][col]=0
# print(arr)

# find all marks greater than 50

# arr=np.array([[99,49,35],[88,92,10]])
# arr2=[]
# for i in range(len(arr)):
#     for j in range(len(arr[i])):
#         if arr[i][j]>50:
#             arr2.append(int(arr[i][j]))
# print(arr2)