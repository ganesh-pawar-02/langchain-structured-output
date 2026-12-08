from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str = "Ganesh"
    age : Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10 , description='A decimal value representing the cgpa of the student')

new_student = {'age' : '30','email':'abc@gmail.com', 'cgpa':9}

student = Student(**new_student)
student_dict = dict(student)
print(student_dict['age'])