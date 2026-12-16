

# class Employee:

#     Organization = "TCS"

#     def __init__(self,emp_id,emp_name,emp_salary):
#         self.emp_id = emp_id
#         self.emp_name = emp_name
#         self.emp_salary = emp_salary

#     def display(self):
#         print("Emp_id:",self.emp_id)
#         print("Emp_name:",self.emp_name)
#         print("Emp_salary:",self.emp_salary)
#         print("Organization:",Employee.Organization)

# class Manager(Employee):

#     def __init__(self,emp_id,emp_name,emp_salary,department,bonus):
#         super().__init__(emp_id,emp_name,emp_salary)
#         self.department = department
#         self.bonus = bonus

#     def caluculate_salary(self):
#         total_salary = self.emp_salary + self.bonus

#         print("Department:",self.department)
#         print("Bonus:",self.bonus)
#         print("Total Salary:",total_salary)

# z = Manager(101,"vamsi",4000,"CSE",6000)
# z1 = Manager(102,"Ballu",5000,"ECE",5000)
# print("Employee Details")
# print()
# z.display()
# print("Manager Details")
# print()
# z.caluculate_salary()
# print()
# print("Employee Details")
# z1.display()
# print()
# print("Manager Details")
# z1.caluculate_salary()

# class PersonalDetails:

#     def __init__(self,student_name,Age,Mobile):
#         self.student_name = student_name
#         self.Age = Age
#         self.Mobile = Mobile

#     def display(self):

#         print("Student:",self.student_name)
#         print("Age:",self.Age)
#         print("Mobile:",self.Mobile)

# class AcademicDetails:

#     def __init__(self,college_name,course,percentage):
#         self.college_name = college_name
#         self.course = course
#         self.percentage = percentage

#     def display1(self):

#         print("College:",self.college_name)
#         print("Course:",self.course)
#         print("Percentage",self.percentage)

# class Student(PersonalDetails,AcademicDetails):

#     def __init__ (self,student_name,age,mobile,college_name,course,percentage):
#         PersonalDetails.__init__(self,student_name,age,mobile)
#         AcademicDetails.__init__(self,college_name,course,percentage)

#     def check_result(self):
#         if self.percentage >=40:
#             print("Pass")
#         else:
#             print("Fail")

# s1 = Student("vamsi",23,8328558002,"Rise","ECE",50)
# s2 = Student("Ball",34,9347303064,"Gandhi","CSE",35)
# print("PersonalDetails")
# s1.display()
# print("AcademicDetails")
# s1.display1()
# s1.check_result()
# print()
# s2.display()
# print()
# s2.display1()
# s2.check_result()


class Employee:

    def __init__(self,emp_id,name,salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display(self):

        print("ID:",self.emp_id)
        print("Name:",self.name)
        print("Salary:",self.salary)

class Developer(Employee):

    def __init__(self,emp_id,name,salary,language,experience):
        super().__init__(emp_id,name,salary)

        self.language = language
        self.experiance = experience

    def display_developer(self):

        print("Language:",self.language)
        print("Experience:",self.experiance)

class SeniorDeveloper(Developer):

    def __init__(self,emp_id,name,salary,language,experience,bonus,pbounus):
        super().__init__(emp_id,name,salary,language,experience,)

        self.bonus = bonus
        self.pbounus = pbounus

    def caluculate_salary(self):

        total_salary = self.salary + self.pbounus + self.bonus
        print("Salary:",total_salary)



s = SeniorDeveloper(1,"Vamsi",100000,"English",5,50000,50000)
s1 = s = SeniorDeveloper(2,"Ballu",50000,"Maths",10,2500,2500)
s.display()

s.display_developer()

s.caluculate_salary()
print()
s1.display()
s1.display_developer()
s1.caluculate_salary()












   

 





    



















        
        

