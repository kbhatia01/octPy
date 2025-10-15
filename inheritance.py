
class Parent:
    def __init__(self):
        print("Parent constructor")
        self.eyes = 2

    def speak(self):
        print("Parent speak")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor")
        self.legs = 2

    def speak(self):
        print("Child speak")

#
#
# c = Child()
# print(c.eyes)
# c.speak()
#
# Multiple Inheritance
class Parent1:
    def __init__(self):
        print("Parent1 constructor")
        self.eyes = 2
    def func1(self):
        print("Parent1 func1")


class Parent2:
    def __init__(self):
        print("Parent2 constructor")

    def func1(self):
        print("Parent2 func1")

class child1(Parent1, Parent2):
    def __init__(self):
        super().__init__()
        Parent2.__init__(self)
        print("child1 constructor")
c = child1()

print(child1.mro())

c.func1()

Parent2.func1(c)

#  Hirarchy..
class CEO:
    def __init__(self):
        print("CEO constructor")

    def finance(self):
        print("CEO finance")

class Director1(CEO):
    def __init__(self):
        print("Director1 constructor")

    def salaries(self):
        print("Director1 salaries")

class Director2(CEO):
    def __init__(self):
        print("Director2 constructor")

    def salaries(self):
        print("Director2 salaries")

class Manager(Director1):
    def __init__(self):
        print("Manager1 constructor")

    def work(self):
        print("Manager1 work")


m1 = Manager()
m1.salaries()
m1.finance()



# TODO: Hybrid, Multilevel inheritance..