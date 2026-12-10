import matplotlib.pyplot as plt

# #line chart on monthly sales

# # months = ["Jan", "Feb", "Mar", "Apr", "May"]
# # sales = [20, 35, 30, 50, 65]
# # plt.plot(months, sales,color="red",marker="*")
# # plt.title("Monthly Sales")
# # plt.xlabel("Month")
# # plt.ylabel("Sales")
# # plt.grid()
# # plt.show()

# #piechart

# labels = ["Python", "Java", "SQL", "Other"]
# sizes = [40, 30, 20, 10]
# plt.figure(figsize=(6, 5))
# plt.pie(sizes, labels=labels, autopct="%1.0f%%", startangle=90)
# plt.title("4. Pie Chart")
# plt.show()


# # p = out / "04_pie_chart.png"; plt.tight_layout(); plt.savefig(p, dpi=150); plt.close(); files.append(p)
# # x = [1, 2, 3, 4, 5]
# # y = [10, 20, 30, 40, 50]

# # plt.plot(x, y)
# # plt.show()

### HomeWork###
 
 
#subplot
import matplotlib.pyplot as plt

fig, ax = plt.subplots(2, 3, figsize=(18, 6))

ax[0, 0].plot([1,2,3], [10, 20, 18])
ax[0, 0].set_title("Line")

# ax[0, 1].bar(["A","B","C"],[10, 20, 18])
# ax[0, 1].set_title("Bar")

# ax[1, 0].scatter([1,2,3],[10, 20, 15])
# ax[1, 0].set_title("scatter")

# ax[1, 1].plot([1,2,3],[5, 15,10])
# ax[1, 1].set_title("Another Line")


# ax[0, 2].bar(["A","B","C"],[10, 15,10])
# ax[0, 2].set_title("Bar")


# ax[1, 2].bar([1,2,3],[5, 15,10])
# ax[1, 2].set_title("Bar")

# ax[1, 1].hist([1,2,3],[5, 10, 15])
# ax[1, 2].set_title("Histogram")