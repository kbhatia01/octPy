from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        raise NotImplementedError()

class Car(Vehicle):

    def start(self):
        print("Car started")
    # pass


v = Car()
v.start()

class Audi(Car):
    def stop(self):
        print("Audi stopped")

a = Audi()
a.start()


# static methods

class MathUtils:
    c = 5
    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def add_with_constant(cls, a, b):
        return cls.c + a + b



print(MathUtils.add(1, 2))
m = MathUtils()
print(m.add(1, 2))

print(m.add_with_constant(1, 2))

MathUtils.add_with_constant(1, 2)
