import pandas as pd
import numpy as np

#              """  Series """
# marks = pd.Series([56,78,90,30])
# print(marks)
# print(marks[0])

# a = [1, 7, 2]
# myvar = pd.Series(a, index = ["x", "y", "z"])
# print(myvar)

# calories = {"day1": 420, "day2": 380, "day3": 390}
# myvar = pd.Series(calories)
# print(myvar)
# print(type(calories))

#                """  Data Frames """

# data frame in dictonaries
# data = {
#   "calories": [420, 380, 390],
#   "duration": [50, 40, 45]
# }
# print(pd.DataFrame(data))

# data frame in lists
# data =[["Sreeyah",13],["Harshith",27],["Bujjigadu",2],["Bujjamma",1]]
# col=["name","age"]
# df=pd.DataFrame(data,columns=col)
# print(df.head())
# print()
# print(df.tail())
# print()
# print(df.shape)
# print()
# print(df.size)
# print()
# print(df.columns)
# print()
# print(df.dtypes)
# print()
# print(df.info())
# print()
# print(df.describe())

# Data Frames in numpy 
# # n=np.array([[1,2],[3,4]])
# # print(pd.DataFrame(n))


df = pd.read_csv("jobs.csv")
print(df.head())
print()
print(df.tail())
print()
print(df.shape)
print()
print(df.size)
print()
print(df.columns)
print()
print(df.dtypes)
print()
print(df.info())
print()
# print(df.describe())
# print(df.values())
print(df.count())
# # print(df)
# print(pd.options.display.max_rows) 

# print(df.to_string()) 
