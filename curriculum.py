"""
FunLearners Platform — Curriculum Engine
Manages courses, lessons, and learning tracks for beginner programmers.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class Exercise:
    id: str
    title: str
    prompt: str
    starter_code: str
    solution_hint: str
    difficulty: str  # "easy", "medium", "hard"
    points: int = 10


@dataclass
class Lesson:
    id: str
    title: str
    language: str
    concept: str
    explanation: str
    example_code: str
    exercises: List[Exercise] = field(default_factory=list)

    def total_points(self) -> int:
        return sum(e.points for e in self.exercises)


@dataclass
class Course:
    id: str
    title: str
    language: str
    description: str
    level: str  # "beginner", "intermediate"
    lessons: List[Lesson] = field(default_factory=list)

    def total_lessons(self) -> int:
        return len(self.lessons)

    def total_points(self) -> int:
        return sum(l.total_points() for l in self.lessons)


def build_python_course() -> Course:
    lessons = [
        Lesson(
            id="py-01",
            title="Variables & Data Types",
            language="Python",
            concept="variables",
            explanation=(
                "A variable stores a value you can use later.\n"
                "Python has 4 basic types: int, float, str, bool.\n"
                "You don't need to declare the type — Python figures it out."
            ),
            example_code=(
                "name = 'Adhiman'   # str\n"
                "age = 20           # int\n"
                "gpa = 3.85         # float\n"
                "is_student = True  # bool\n"
                "print(name, age)"
            ),
            exercises=[
                Exercise(
                    id="py-01-ex1",
                    title="Store your info",
                    prompt="Create variables for your name, age, and favourite subject. Print all three.",
                    starter_code="# Your code here\nname = \nage = \nsubject = ",
                    solution_hint="Use = to assign, print() to display",
                    difficulty="easy",
                    points=10,
                ),
                Exercise(
                    id="py-01-ex2",
                    title="Type checker",
                    prompt="Create one variable of each type (int, float, str, bool) and print type() of each.",
                    starter_code="# Create 4 variables, one of each type\n",
                    solution_hint="Use type(variable) to check the type",
                    difficulty="easy",
                    points=15,
                ),
            ],
        ),
        Lesson(
            id="py-02",
            title="Loops & Iteration",
            language="Python",
            concept="loops",
            explanation=(
                "Loops let you repeat code without rewriting it.\n"
                "for loops iterate over a sequence.\n"
                "while loops run as long as a condition is True."
            ),
            example_code=(
                "# for loop\n"
                "for i in range(5):\n"
                "    print(i)\n\n"
                "# while loop\n"
                "count = 0\n"
                "while count < 3:\n"
                "    print('counting:', count)\n"
                "    count += 1"
            ),
            exercises=[
                Exercise(
                    id="py-02-ex1",
                    title="Count to 10",
                    prompt="Use a for loop to print numbers 1 through 10.",
                    starter_code="for i in range(...):\n    print(...)",
                    solution_hint="range(1, 11) gives you 1 to 10",
                    difficulty="easy",
                    points=10,
                ),
                Exercise(
                    id="py-02-ex2",
                    title="Sum of a list",
                    prompt="Given numbers = [4, 7, 2, 9, 1], use a loop to calculate and print the total.",
                    starter_code="numbers = [4, 7, 2, 9, 1]\ntotal = 0\n# loop here",
                    solution_hint="Add each number to total inside the loop",
                    difficulty="medium",
                    points=20,
                ),
            ],
        ),
        Lesson(
            id="py-03",
            title="Functions",
            language="Python",
            concept="functions",
            explanation=(
                "Functions let you package code to reuse it.\n"
                "def defines a function. return sends back a value.\n"
                "Parameters are inputs; return values are outputs."
            ),
            example_code=(
                "def greet(name):\n"
                "    return f'Hello, {name}!'\n\n"
                "message = greet('Adhiman')\n"
                "print(message)"
            ),
            exercises=[
                Exercise(
                    id="py-03-ex1",
                    title="Area calculator",
                    prompt="Write a function area(width, height) that returns width * height.",
                    starter_code="def area(width, height):\n    # your code here\n    pass",
                    solution_hint="return width * height",
                    difficulty="easy",
                    points=10,
                ),
                Exercise(
                    id="py-03-ex2",
                    title="FizzBuzz function",
                    prompt="Write fizzbuzz(n) that returns 'Fizz' if n divisible by 3, 'Buzz' if by 5, 'FizzBuzz' if both, else the number.",
                    starter_code="def fizzbuzz(n):\n    # your code here\n    pass",
                    solution_hint="Use % operator to check divisibility",
                    difficulty="medium",
                    points=25,
                ),
            ],
        ),
        Lesson(
            id="py-04",
            title="Lists & Dictionaries",
            language="Python",
            concept="data structures",
            explanation=(
                "Lists store ordered collections: [1, 2, 3]\n"
                "Dictionaries store key-value pairs: {'name': 'Adhiman'}\n"
                "Both are mutable — you can change them after creation."
            ),
            example_code=(
                "# List\n"
                "fruits = ['apple', 'banana', 'mango']\n"
                "fruits.append('cherry')\n"
                "print(fruits[0])  # apple\n\n"
                "# Dictionary\n"
                "student = {'name': 'Adhiman', 'gpa': 3.85}\n"
                "print(student['name'])"
            ),
            exercises=[
                Exercise(
                    id="py-04-ex1",
                    title="Top 5 list",
                    prompt="Create a list of your 5 favourite foods. Print the first and last item.",
                    starter_code="foods = [...]\n# print first and last",
                    solution_hint="Use index [0] for first, [-1] for last",
                    difficulty="easy",
                    points=10,
                ),
                Exercise(
                    id="py-04-ex2",
                    title="Student record",
                    prompt="Create a dictionary for a student with keys: name, age, gpa, courses (a list). Print each value.",
                    starter_code="student = {}\n# add keys and values",
                    solution_hint="courses value should be a list inside the dict",
                    difficulty="medium",
                    points=20,
                ),
            ],
        ),
    ]

    return Course(
        id="py-beginner",
        title="Python for Beginners",
        language="Python",
        description="Learn Python from scratch — variables, loops, functions, and data structures. No experience needed.",
        level="beginner",
        lessons=lessons,
    )
