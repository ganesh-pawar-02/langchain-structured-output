from typing import TypedDict

class Person(TypedDict):

    name:str
    age:int

new_person: Person = {"name":"ganesh","age":20}

print(new_person)