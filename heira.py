# hiera

# class Employee:

#     def __init__(self, name, employee_id):
#         self.name = name
#         self.employee_id = employee_id

#     def display(self):
#         print("Name:", self.name)
#         print("Employee ID:", self.employee_id)


# class Developer(Employee):

#     def __init__(self, name, employee_id, p_language):
#         super().__init__(name, employee_id)
#         self.language = p_language

#     def work(self):
#         print("Programming Language:", self.language)


# class Tester(Employee):

#     def __init__(self, name, employee_id, tools):
#         super().__init__(name, employee_id)
#         self.tools = tools

#     def work(self):
#         print("Testing Tool:", self.tools)


# # Developer object
# d = Developer("Vamsi", "001", "Python")

# d.display()
# d.work()

# print("-------------------")

# # Tester object
# t = Tester("Rahul", "002", "Selenium")

# t.display()
# t.work()



class Vehicle:

    def __init__(self,brand,model,year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_details(self):

        print("Brand:",self.brand)
        print("Model:",self.model)
        print("Year:",self.year)

class Car(Vehicle):

    def __init__(self,brand,model,year,no_doors,fuel_type):
        super().__init__(brand,model,year)

        self.no_doors = no_doors
        self.fuel_type = fuel_type

    def car_details(self):

        print("Doors:",self.no_doors)
        print("Fuel:",self.fuel_type)

class Bike(Vehicle):

    def __init__(self,brand,model,year,bike_type,engine_cc):
        super().__init__(brand,model,year)

        self.bike = bike_type
        self.engine = engine_cc

    def bike_details(self):

        print("Bike Type:",self.bike)
        print("Engine Cc:",self.engine)



c = Car("Kia","2014","2026","6","Petrol")
c.display_details()
c.car_details()

print()

b = Bike("Duke","2016","2026","Electric","155")
c.display_details()
b.bike_details()





