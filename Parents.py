class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.lastname, self.firstname)


class Student(Person):
    def __init__(self, fname, lname, year):
        fname, lname = fname, lname
        super().__init__(fname, lname)
        self.graduationyear = year

    def welcome(self):
        print(f"Welcome {self.firstname}, {self.lastname}, {self.graduationyear}")

yman = Student("재석", "유", 2019)
yman.printname()
print(yman.graduationyear)
yman.welcome()
#p1 = Person(fname: '재석', lname: '유')