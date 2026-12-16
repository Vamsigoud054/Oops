#Oops Principles - Major Pillers

# base to derived..
# Single level
# Multilevel
# Multiple
# Hierarchical
# Hybrid



# single level....
# class Sample1:

#     def m1(self):
#         print("Iam M1")

# class Sample2(Sample1):


#     def m2(self):
#         print("Iam from m2")

#     def m3(self):
#         print("Iam M3")
#         super().m1()
#         self.m2()
#         print("Iamm from M3 class")

# z = Sample2()
# z.m3()

  

### Multi level ...

# class Sample1:

#     def m1(self):
#         print("Iam M1")

# class Sample2(Sample1):

#     def m2(self):
#         print("Iam m2")

# class Sample3(Sample2):
#     def m3(self):
#         print("Iam m3")
#         super().m2()
#         super().m1()


# emp = Sample3()
# emp.m3()


###- Multible Inheritance..

class Sample:

    def m1(self):
        print("Hello M1")

class Sample1:

    def __init(self):
        print("Welcome")

    def m2(self):
        print("Hello M2")

class Sample3(Sample,Sample1):

    def m3(self):
        print("Iam M3")

emp = Sample3()
emp.m1()
emp.m2()
emp.m3()





 
