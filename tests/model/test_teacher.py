from datetime import date

from models.teacher import Teacher


def test_teacher_creation():
    teacher = Teacher("Rafael", "Alves", 20, date(2999,12,29))

    assert teacher.first_name == "Rafael"
    assert teacher.last_name == "Alves"
    assert teacher.age == 20
    assert teacher.courses_teached == []