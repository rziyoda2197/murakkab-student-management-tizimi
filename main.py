import json

class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

class School:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def calculate_average_grade(self):
        if not self.students:
            return 0
        total_grade = sum(sum(student.grades) for student in self.students)
        return total_grade / (len(self.students) * len(self.students[0].grades))

    def save_to_file(self):
        data = []
        for student in self.students:
            student_data = {
                'name': student.name,
                'age': student.age,
                'grades': student.grades
            }
            data.append(student_data)
        with open(self.filename, 'w') as f:
            json.dump(data, f)

    def load_from_file(self):
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                for student_data in data:
                    student = Student(student_data['name'], student_data['age'], student_data['grades'])
                    self.students.append(student)
        except FileNotFoundError:
            pass

# Test
school = School('students.json')
student1 = Student('Ali', 20, [90, 80, 70])
student2 = Student('Vali', 21, [95, 85, 75])
school.add_student(student1)
school.add_student(student2)
school.save_to_file()
school.load_from_file()
print(school.calculate_average_grade())
```

Kodda quyidagilar mavjud:

- `Student` klassi: talabaning ismi, yoshi va baholarini saqlaydi.
- `School` klassi: maktabning ma'lumotlarini saqlaydi, talabalar qo'shadi, o'rtacha bahoni hisoblaydi va ma'lumotlarni JSON faylga saqlaydi/yuklaydi.
- `add_student` metod: talabani qo'shadi.
- `calculate_average_grade` metod: o'rtacha bahoni hisoblaydi.
- `save_to_file` metod: ma'lumotlarni JSON faylga saqlaydi.
- `load_from_file` metod: ma'lumotlarni JSON fayldan yuklaydi.
- Test: maktab obyekti yaratiladi, talabalar qo'shadi, ma'lumotlarni saqlaydi, ma'lumotlarni yuklaydi va o'rtacha bahoni hisoblaydi.
