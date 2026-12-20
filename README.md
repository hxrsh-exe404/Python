<div align="center">

# 🐍 Python — From Zero to OOP

### *My complete Python learning journey, chapter by chapter.*

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Learning%20in%20Progress-brightgreen?style=for-the-badge)
![Made with Love](https://img.shields.io/badge/Made%20with-❤️-red?style=for-the-badge)
![GitHub Repo stars](https://img.shields.io/github/stars/hxrsh-exe404/Python?style=for-the-badge&color=yellow)

**From the basics to OOP: clean code, clear examples, zero fluff.** 🚀

</div>

---

## 👋 About This Repo

This repository documents my **Python learning journey**. Every chapter pairs core concepts with hands-on practice code, so anyone starting out with Python can learn by reading and running real examples.

If you're a beginner, follow the chapters **in order**. Each one builds on the previous. 🧱

---

## 📚 Table of Contents

| # | Chapter | What You'll Learn |
|---|---------|-------------------|
| 01 | [Variables & Data Types](#-01-variables--data-types) | Variables, int, float, str, bool, type casting |
| 02 | [Strings & Conditional Statements](#-02-strings--conditional-statements) | String methods, slicing, if / elif / else |
| 03 | [List & Tuple](#-03-list--tuple) | Ordered collections, indexing, methods |
| 04 | [Dictionary & Set](#-04-dictionary--set) | Key-value pairs, unique items, set operations |
| 05 | [Loops](#-05-loops) | for, while, break, continue, nested loops |
| 06 | [Functions & Recursion](#-06-functions--recursion) | def, arguments, return, lambda, recursion |
| 07 | [Input & Output](#-07-input--output) | input(), print(), formatting, file handling |
| 08 | [OOP in Python](#-08-oop-in-python--classes--objects) | Classes, objects, constructors, inheritance |

---

## 🧠 01. Variables & Data Types

The foundation of Python. Everything starts here.

- What variables are and the naming rules
- Data types: `int`, `float`, `str`, `bool`, `complex`
- `type()` and type casting
- Multiple assignment and swapping values

```python
name = "Harsh"
age = 20
is_coder = True

print(type(name), type(age), type(is_coder))
```

---

## ✂️ 02. Strings & Conditional Statements

Working with text and teaching your code to make decisions.

- String indexing, slicing, and essential methods (`upper`, `lower`, `strip`, `replace`, `split`, `join`)
- f-strings
- `if`, `elif`, `else`
- Comparison and logical operators (`and`, `or`, `not`)

```python
marks = 82

if marks >= 90:
    print("Topper 🏆")
elif marks >= 75:
    print("Great job 🔥")
else:
    print("Keep pushing 💪")
```

---

## 📦 03. List & Tuple

Storing multiple values in a single variable.

- Creating lists, indexing, and slicing
- `append`, `insert`, `remove`, `pop`, `sort`, `reverse`
- Tuples and immutability
- List vs Tuple: when to use which

```python
fruits = ["apple", "mango", "banana"]
fruits.append("orange")

coords = (10, 20)
```

---

## 🗂️ 04. Dictionary & Set

Fast lookups and unique data.

- Dictionary: key-value pairs, `get`, `keys`, `values`, `items`, `update`
- Set: unique elements, `add`, `remove`
- Set operations: union, intersection, difference

```python
student = {"name": "Harsh", "course": "Python"}
unique_nums = {1, 2, 2, 3, 3}   # {1, 2, 3}
```

---

## 🔁 05. Loops

Repeat tasks the smart way.

- `for` loop and `range()`
- `while` loop
- `break`, `continue`, `pass`
- Nested loops and pattern printing

```python
for i in range(1, 6):
    print("⭐" * i)
```

---

## 🧩 06. Functions & Recursion

Write code that's reusable and clean.

- Defining and calling functions
- Arguments: positional, keyword, default, `*args`, `**kwargs`
- The `return` statement
- Lambda functions
- Recursion (factorial, Fibonacci)

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))   # 120
```

---

## ⌨️ 07. Input & Output

Make your programs interactive.

- Taking user input with `input()`
- `print()` parameters (`sep`, `end`)
- String formatting
- Basic file handling (read / write)

```python
name = input("What's your name? ")
print(f"Welcome, {name}! 😎")
```

---

## 🏗️ 08. OOP in Python — Classes & Objects

Where real-world programming begins.

- Classes and objects
- The `__init__` constructor and `self`
- Instance vs class variables
- Methods
- Inheritance, encapsulation, polymorphism, abstraction

```python
class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def drive(self):
        print(f"{self.brand} is running at {self.speed} km/h 🏎️")

my_car = Car("BMW", 120)
my_car.drive()
```

---

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/hxrsh-exe404/Python.git

# 2. Move into the folder
cd Python

# 3. Run any file
python filename.py
```

> 💡 **Requirement:** Python 3.x must be installed. Check with `python --version`.

---

## 🗺️ Roadmap

- [x] Variables & Data Types
- [x] Strings & Conditional Statements
- [x] List & Tuple
- [x] Dictionary & Set
- [x] Loops
- [x] Functions & Recursion
- [x] Input & Output
- [x] OOP: Classes & Objects
- [ ] File Handling (deep dive)
- [ ] Exception Handling
- [ ] Modules & Libraries
- [ ] Mini Projects 🔥

---

## 🤝 Contributing

Found a bug or have an idea to improve something?

1. **Fork** the repo 🍴
2. Create a new branch: `git checkout -b feature/cool-idea`
3. Commit your changes: `git commit -m "Add cool stuff"`
4. Push and open a **Pull Request** 🎉

---

## ⭐ Support

If this repo helped you, drop a **star**. It keeps me motivated to add more chapters! 🙌

---

<div align="center">

### Made with 💻 and ☕ by [Harsh](https://github.com/hxrsh-exe404)

*"Write code, make mistakes, learn, repeat."* 🔁

</div>
