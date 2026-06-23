class Student:

    def __init__(self, sid, name, age, course, marks):
        self.sid = sid
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total()/3

    def grade(self):

        avg = self.average()

        if avg >= 90:
            return "A"

        elif avg >= 75:
            return "B"

        elif avg >= 60:
            return "C"

        else:
            return "Fail"

    def display(self):

        print("\n---------------------")
        print("ID :", self.sid)
        print("Name :", self.name)
        print("Age :", self.age)
        print("Course :", self.course)
        print("Marks :", self.marks)
        print("Total :", self.total())
        print("Average :", round(self.average(),2))
        print("Grade :", self.grade())
        print("---------------------")