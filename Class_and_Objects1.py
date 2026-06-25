from abc import ABC, abstractmethod

class Books():
    pass

    def __init__(self, rank, author,genre):
        self.rank = rank
        self.author = author
        self.genre = genre

    def rankinc(self):
        self.rank = (self.rank - 1)

Shatter_Me = Books(3, "Mafi","Fantasy")
AGGGTM = Books(2,"Jackson", "Mystery")
print(Shatter_Me.author)
print(Shatter_Me.rank)
Shatter_Me.rankinc()
print(Shatter_Me.rank)

# Inheritance
class Tropes(Books):
    def __init__(self, rank, author, genre, trope2):
        super().__init__(rank, author, genre)
        self.trope2 = trope2

EtoL = Tropes(2,"Jackson", "Romance", "Ex")
PinC = Tropes(3,"Jackson", "LightRomance", "")

print(EtoL.genre, PinC.genre)
# It is referencing its parent class = called superclass.
PinC.trope2 = "Crime"
print(PinC.__dict__)
# Prints it's contents in Dictionary Variable Format
print(help(EtoL))
# Shows the order used to solve this problem and produce and output.

print(EtoL.trope2)


# Abstraction
# check the top for the import section

class Employee(ABC):
    @abstractmethod
    def salinc(self):
        pass

class Manager(Employee):
    def __init__(self, salary, rank):
        self.salary = salary
        self.rank = rank
    def salinc(self):
        self.salary = (self.salary*1.1)

Max = Manager(2000,5)
print(Max.salary)
Max.salinc()
print(Max.salary)
# Abstraction worked and the function is called per use and used in any way defined in the subclass.