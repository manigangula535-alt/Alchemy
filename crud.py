from models import Student

def add_student(session, name, age):
    student = Student(name=name, age=age)
    session.add(student)
    session.commit()
    print("Student added")

def get_students(session):
    return session.query(Student).all()

def update_student(session, student_id, new_name):
    student = session.query(Student).filter_by(id=student_id).first()
    if student:
        student.name = new_name
        session.commit()
        print("Updated successfully")
    else:
        print("Student not found")

def delete_student(session, student_id):
    student = session.query(Student).filter_by(id=student_id).first()
    if student:
        session.delete(student)
        session.commit()
        print("Deleted successfully")
    else:
        print("Student not found")