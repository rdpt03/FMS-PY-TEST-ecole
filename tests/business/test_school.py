from datetime import date

from business.school import School
from models.student import Student
from models.teacher import Teacher



def test_add_course() -> None:
    """Ajout du cours course à la liste des cours."""
    #school.add_course(Course("name",date(2026,10,10) , date(2027,1,1), )
    ...

def test_add_teacher() -> None:
    school = School()
    teacher = Teacher("Mor", "DIOP", 154, date(2025, 9, 5))
    school.add_teacher(teacher)
    assert school.teachers[0].first_name == "Mor"


def test_add_student() -> None:
    school = School()
    student = Student("Theo", "Sarrane", 178 )
    school.add_student(student)
    assert school.students[0].first_name == "Theo"
    assert school.students[0].student_nbr == 1