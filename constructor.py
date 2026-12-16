# class Employee:
#     def __init__(self):
#         print("I am from Consrtuctor Method")

#     def display(self):

#         print("Iam from Display Method")

# emp = Employee()
# emp.display()
# # emp1 = Employee()

# create a method with constructore


# class Employee:

#     def __init__(self,name,salary):
#         print("Employee Name",name)
#         print("Employee Salary",salary)

#     def display(self,name):
#         print("Name",name)


# emp = Employee("vamsi","10000")
# emp.display("damsi")

# create multible constructer

# class Employee:

#     def __init__(self):
#         print("Vamsi")
#     def __init__(self):
#         print("Ballu")
#     # latest one will execute...Method overloading..

# emp = Employee()

#how to count total number of objetcs created for a single class


class Employee:
    count = 0

    def __init__(self):
        Employee.count += 1

emp = Employee()
emp2 = Employee()
emp3 = Employee()
print("Total number of objects created",Employee.count)