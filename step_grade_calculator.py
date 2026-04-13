# TANUSH FATEHCHANDKA (RA2511056010113) - DONE
# VIRAJ CHITLANGIA (RA2511056010140) - DONE

# C1
class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

class Enrollment:
    def __init__(self, name, age, course):
        self.student = Student(name, age, course)

# C2 
class ProfileViewer:
    def __init__(self, student):
        self.student = student 
    def display(self):
        print(f"Name: {self.student.name}, Age: {self.student.age}, Course: {self.student.course}")

# C3
class ScoreTracker:
    def __init__(self, student):
        self.student = student
    def getTotal(self, scores):
        self.total = 0
        for i in scores:
            self.total += i
        return self.total

# C4 
class GradeChecker:
    def __init__(self, student):
        self.student = student
    def hasPassed(self, scores, passMark):
        for i in scores:
            if i<passMark:
                return False
        return True

# C5
class WelcomeDesk:
    def __init__(self, student):
        self.student = student
    def greetByCourse(self, validCourses):
        for i in validCourses:
            if i == self.student.course:
                print(f"Welcome, {self.student.name}! Your course is approved")
                return 
        print("Course not recognized")

# C6
class SummaryReport:
    def __init__(self, student, total, passedStatus):
        self.student = student
        self.total = total
        self.passed = passedStatus
    def printReport(self):
        print("Name: ",self.student.name)
        print("Total Score:", self.total)
        if self.passed:
            print(self.student.name, "has passed.")
        else:
            print(self.student.name, "has failed")

# MERGED SECTION (MAIN)
validCourses = ["Java", "Python"]
scores = [85,90,72]

e = Enrollment("Alice", 20, "Java")

pv = ProfileViewer(e.student)
pv.display()

st = ScoreTracker(e.student)
total = st.getTotal(scores)

gc = GradeChecker(e.student)
passed = gc.hasPassed(scores, 50)

wd = WelcomeDesk(e.student)
wd.greetByCourse(validCourses)

sr = SummaryReport(e.student, total, passed)
sr.printReport(), total, passed)
sr.printReport()
