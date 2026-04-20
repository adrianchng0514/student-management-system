class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
    
    def get_grade(self):
        if self.score >= 80: 
            return "HD"
        elif self.score >= 70:
            return "D"
        elif self.score >= 60:
            return "C"
        elif self.score >= 50:
            return "P"
        else:
            return "Fail"
        
    def get_info(self):
        grade = self.get_grade()
        print("Name:", self.name, "| Score:", self.score, "| Grade:", grade)
        
students = [] 

while True:
    print("===== Student Managing System =====")
    print("1 - add student")
    print("2 - show all students")
    print("3 - check student")
    print("4 - class statistics")
    print("5 - leave")
    
    choice = input("\n请选择：")
    
    if choice == "1":
        name = input("Enter student name: ")
        score = int(input("Enter score: "))
        student = Student(name, score)
        students.append(student)
        print(name, "added successfully!")
    elif choice == "2":
        if len(students) == 0:
            print("No students yet!")
        else:
            print("\n===== All Students =====")
            for student in students:
                student.get_info()
    elif choice == "3":
        search = input("Enter student name to search: ")
        found = False
        for student in students:
            if student.name == search:
                student.get_info()
                found = True
            if not found:
                print("Student not found!")
    elif choice == "4":
        if len(students) == 0:
            print("No students yet!")
        else:
            scores = [student.score for student in students]
            print("\n===== Class Statistics =====")
            print("Total students:", len(students))
            print("Average score:", round(sum(scores)/len(scores), 1))
            print("Highest score:", max(scores))
            print("Lowest score:", min(scores))
    elif choice == "5":
        break
    else:
        print("please enter 1 to 5")
