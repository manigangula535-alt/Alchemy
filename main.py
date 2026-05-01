from database import engine, SessionLocal, Base
import models
import crud

# Create tables
Base.metadata.create_all(bind=engine)

# Create session
session = SessionLocal()

# Perform operations
crud.add_student(session, "John", 20)
crud.add_student(session, "Alice", 22)

print("\nAll Students:")
students = crud.get_students(session)
for s in students:
    print(s.id, s.name, s.age)

crud.update_student(session, 1, "David")

print("\nAfter Update:")
students = crud.get_students(session)
for s in students:
    print(s.id, s.name, s.age)

crud.delete_student(session, 2)

print("\nAfter Delete:")
students = crud.get_students(session)
for s in students:
    print(s.id, s.name, s.age)