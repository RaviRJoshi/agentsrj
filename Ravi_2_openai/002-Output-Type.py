
# Output Type Example (both using dataclass and pydantic BaseModel)

from dataclasses import dataclass

from agents import Agent, Runner
from pydantic import BaseModel

MODEL="gpt-5.4-mini"

@dataclass
class Student:
    name: str
    age: int
    grade: str

class Person(BaseModel):
    name: str
    age: int
    occupation: str

person_extractor_agent = Agent (
                                name="Person Extractor",
                                instructions="Extract the person's information.",
                                model=MODEL,
                                output_type=Person
)

student_extractor_agent = Agent (
                                name="Student Extractor",
                                instructions="Extract the student's information.",
                                model=MODEL,
                                output_type=Student
)

result = Runner.run_sync(person_extractor_agent, "John Smith is 35 years old and works as a software engineer.")
print(result.final_output)
person = result.final_output
print(person.name)
print(person.age)
print(person.occupation)

result2 = Runner.run_sync(student_extractor_agent, "Alice is 12 years old and is in 7th grade.")
print(result2.final_output)
student = result2.final_output
print(student.name)
print(student.age)
print(student.grade)