from datetime import date

from business.school import School
from models.course import Course
from models.student import Student
from models.teacher import Teacher


################################TEST SCHOOL#######################################
def test_add_course_to_school(mocker) -> None:
    #create objects
    school = School()
    course = mocker.Mock()

    #add course to school
    school.add_course(course)
    #check
    assert course in school.courses


def test_add_teacher_to_school(mocker) -> None:
    #creation ecole et prof
    school = School()
    teacher = mocker.Mock()
    #creation liste

    #mettre prof dans l'ecole
    school.add_teacher(teacher)

    #verifier
    assert teacher in school.teachers
    #mocker.patch.object(teacher, 'courses_teached', [])


def test_add_student_to_school(mocker) -> None:
    school = School()
    student = mocker.Mock()
    school.add_student(student)
    assert student in school.students


###############################################TEST COURSE######################################################
def test_add_student_to_course_b(mocker):
    # 1. Création des objets réels
    course = Course("Chimie", date(2024, 2, 26), date(2024, 3, 15))

    # op peut aussi mocker l'objet student
    student = mocker.Mock()
    # On simule l'attribut courses_taken avec une "fausse liste"
    student.courses_taken = mocker.Mock()
    course.add_student(student)

    # Vérifie l'état côté course
    assert student in course.students_taking_it

    # Vérifie l'interaction côté student
    student.courses_taken.append.assert_called_once_with(course)

#mock -> espece de placeholder

#assert_called_once_with ->


#----------------------------
def test_add_student_to_course(mocker):
    # Création d'un cours et d'un étudiant
    course = Course("Chimie", date(2024, 2, 26), date(2024, 3, 15))
    student = mocker.Mock()

    # Mock de la liste des cours suivis par l'étudiant pour isoler le test
    mocker.patch.object(student, 'courses_taken', [])

    # Ajoute l'étudiant au cours
    course.add_student(student)

    # Vérifie que l'étudiant est bien ajouté à la liste des étudiants du cours
    assert student in course.students_taking_it
    # Vérifie que le cours est bien ajouté à la liste des cours de l'étudiant
    assert course in student.courses_taken


    #mocker é algo como placeholder, agora parece claro