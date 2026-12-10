# """         Single Inheritance      """
# # class emp:
# #     def work(sect): 
# #         print("working")
# # class dev:
# #     def develope(self): 
# #         print("Developing")
# # d = dev()
# # d = emp()
# # d.work()
# # d.develope()

# class company:
#     c_name="Codegnan"
#     def rules(self):
#         print("Work at Codegnan")
# class Employee(company):
#     def work(self):
#         print("Employee work")
# emp1=Employee()
# emp1.work()
# emp1.rules()
    

# """        Multiple Inheritance         """
# # class emp:
# #     def work(sect): 
# #         print("working")
# # class dev:
# #     def develope(self): 
# #         print("Developing")
# # class test(emp,dev): 
# #     def tester(self): 
# #         print("Testing")
# # t= test()
# # t.develope()
# # t.work()
# # t.tester()

# class emp1:
#     def frontend(self):
#         print("Wrok in progress")
# class emp2:
#     def Database(self):
#         print("Ready to deploy")
# class manager(emp1,emp2):
#     def project(self):
#         print("Project deployment Completed")
# m=manager()
# m.Database()

# """        Multi Level      """
# # class emp:
# #     def work(sect): 
# #         print("working")
# # class dev(emp):
# #     def develope(self): 
# #         print("Developing")
# # class test(dev): 
# #     def tester(self): 
# #         print("Testing")
# # t= test()
# # t.develope()
# # t.tester()
# # t.work()

# class principal:
#     def exam(self):
#         print("Exam Schedule released")
# class teacher(principal):
#     def paper_prepare(self):
#         print("Paper preparation completed")
# class student(teacher):
#     def exam_preparation(self):
#         print("Ready to Exam")
# s=student()
# s.exam()
# s.paper_prepare()
# s.exam_preparation()

# """         Hierarchical Inheritance        """
# # class company:
# #     def rules(self):
# #         print("follow the ccompany rules")
# # class HR_Team:
# #     def hiring(self):
# #         print("hiring the employees")
# # class Frontend_team(company):
# #     def design(self):
# #         print("designing the website")
# # class Backend_team(company): 
# #     def python_operations(self):
# #         print("writing the python code to develope the company")
# # hr = HR_Team()
# # f = Frontend_team()
# # b = Backend_team()
# # f.design()
# # hr.hiring()
# # b.python_operations()
# # b.rules()

# class Kitchen: # Single parent Class
#     def ingredients(self):
#         print("Ingredients Taken")
# class Biriyani(Kitchen): # child 1
#     def chicken(self):
#         print("Chicken boiling")
# class cooking(Kitchen):# child 3
#     def Rice(self):
#         print("Rice Boiled")
# class dining(Kitchen): # child 4
#     def d_table(self):
#         print("Food prepared")
# c1=cooking()
# c2=Biriyani()
# c3=dining()

# c2.ingredients()
# c1.Rice()
# c3.d_table()


# """         Hybrid Inheritance          """
# # class company:
# #     def rules(self):
# #         print("follow the ccompany rules")
# # class HR_Team(company):
# #     def hiring(self):
# #         print("hiring the employees")
# # class Frontend_team(company):
# #     def design(self):
# #         print("designing the website")
# # class Backend_team(company): 
# #     def python_operations(self):
# #         print("writing the python code to develope the company")
# # class clients(HR_Team,Backend_team):
# #     def meetups(self):
# #         print("Client meetings")
# # client = clients()
# # hr = HR_Team()
# # f = Frontend_team()
# # b = Backend_team()
# # f.design()
# # hr.hiring()
# # b.python_operations()
# # b.rules()
# # client.meetups()

# class market:
#     def products(self):
#         print("vegetables,fruits and homeproducts avaliable")
# class vegetables(market):
#     def fresh_veg(self):
#         print("Tomatos and potatos are fresh vegetables")
# class fruits(market):
#     def healthy(self):
#         print("Apples and watermelon are good")
# class wastage(vegetables):
#     def cleaning(self):
#         print("cleaning completed")
# w=wastage()
# v=vegetables()
# f=fruits()
# w.fresh_veg()
# v.products()
# f.healthy()

# # class company:
# #     def rules(self):
# #         print("follow the ccompany rules")
# # class HR_Team(company):
# #     def hiring(self):
# #         print("hiring the employees")
# # class Frontend_team(company,HR_Team):
# #     def design(self):
# #         print("designing the website")
# # front = Frontend_team()
# # front.design()
# # front.hiring()
# # front.rules()

# # class company:
# #     def rules(self):
# #         print("follow the ccompany rules")
# # class HR_Team(company):
# #     def hiring(self):
# #         print("hiring the employees")
# # class Frontend_team(HR_Team,company):
# #     def design(self):
# #         print("designing the website")
# # front = Frontend_team()
# # front.design()
# # front.hiring()
# # front.rules()

# """ MRO """
# class A:
#     def greet(self):
#         print("Hello from A")

# class B(A):
#     def greet(self):
#         print("Hello from B")

# class C(A):
#     def greet(self):
#         print("Hello from C")

# class D(B, C):
#     pass

# # Instantiate D
# obj = D()
# obj.greet()

## how error gets
# class student:
#     def read(self):
#         print("reading")
# class working_professional():
#     def work(self):
#         print("working")
# class working_student(working_professional,student): # multiple inheritance
#     def student_work(self):
#         print("Student work completed")
# class Intern(student,working_student): # single inheritance
#     def Internship(self):
#         print("Interns completed")
# class fulltime(Intern):
#     def permenant(self):
#         print("Job Permanented")
# f=fulltime()
# f.Internship()
# f.permenant()
# f.student_work()
# f.work()
# f.read()

# # Without MRO error
# class student:
#     def read(self):
#         print("reading")
# class working_professional():
#     def work(self):
#         print("working")
# class working_student(working_professional,student): # multiple inheritance
#     def student_work(self):
#         print("Student work completed")
# class Intern(working_student,student): # single inheritance
#     def Internship(self):
#         print("Interns completed")
# class fulltime(Intern):
#     def permenant(self):
#         print("Job Permanented")
# f=fulltime()
# f.Internship()
# f.permenant()
# f.student_work()
# f.work()
# f.read()


# """         super method()"""
# # class A:
# #     def method(self):
# #         print("this is parent method")
# # class B(A): 
# #     def method(self):
# #         super().method()
# #         print("this is child")
# # b = B()
# # b.method()

# class laptop:
#     def __init__(self,lap_name,id,ram):
#         self.name=lap_name
#         self._id=id
#         self.__ram=ram
# class about(laptop):
#     def details(self):
#         print(f"Laptop name if {self.name}, Laptop Id is {self._id} and Ram {self.__ram}")
# a=about("Dell",10894,512)
# a.details()

class bankaccount:
    def __init__(self,Accnt_no,Acnt_holder,IFSC_code):
        self.acnt_no=Accnt_no
        self.acnt_holder=self.acnt_holder
        self.ifsc=IFSC_code
class ATM(bankaccount):
    def details(self):
        

