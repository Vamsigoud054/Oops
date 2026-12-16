#global variables,wecan assces in whole program

# a = 10
# class Employee:
#     def display(self):
#         print("Inside diaplay:",a)
# emp = Employee()
# emp.display()
# print()
# print("Outside the class:",a)


#local variables inside function use in insdie function
# class Employee:

#     def display(self):
#         a = 10
#         print("Inside:",a)
# emp = Employee()
# emp.display()
# print("outside:",a)
# #nameerror will come

# #parameterized variables..

# class Employee:

#     def display(self,a=20,b=30):#Inside in that function we will able to use
#         print("A:",a)
#         print("B:",b)

# emp = Employee()
# emp.display()

#class Variables
#inside the class ,outside the method assces class.variable name
#outsdide of the class are we can use

# class Employee:
#     ename = "vamsi"
#     def display(self):
#         print("name:",emp.ename)
# emp = Employee()
# emp.display()
# print()
# print(emp.ename)
# print(Employee.ename)

#instance variables


# class Employee:
#     def display(self):
#         self.name = "vamsi" #this is called Instance Variable..
#         print("name:",emp.name)

#     def vamsi(self):
#         print("hello:",self.name)

# emp =Employee()
# emp.display()
# print()
# emp.vamsi()



#working with class and instance variables

class Institute:

    Institute = "Ashoke It"

    def __init__(self,name,city):
        self.name = name
        self.city = city

    def display(self):

        print("Institute:",Institute.Institute)
        print("Employee",self.name)
        print("City:",self.city)

emp = Institute("vamsi","hyd")
emp1 = Institute("Ballu","Uk")
emp.display()
print()
emp1.display()
emp1.name = "ashoke"
emp1.display()
emp.city ="pune"
emp.display()




    
