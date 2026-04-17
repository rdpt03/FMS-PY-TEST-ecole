from models.student import Student

def test_student_creation():
    student = Student("Rafael", "Alves", 20)

    assert student.first_name == "Rafael"
    assert student.last_name == "Alves"
    assert student.age == 20
    #assert student.student_nbr == 2