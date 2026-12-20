<div align="center">

# 🐍 Python — From Zero to OOP

### *Mera Python seekhne ka poora safar, chapter by chapter.*

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Learning%20in%20Progress-brightgreen?style=for-the-badge)
![Made with Love](https://img.shields.io/badge/Made%20with-❤️-red?style=for-the-badge)
![GitHub Repo stars](https://img.shields.io/github/stars/hxrsh-exe404/Python?style=for-the-badge&color=yellow)

**Basics se lekar OOP tak — simple code, clear examples, zero bakchodi.** 🚀

</div>

---

## 👋 About This Repo

Yeh repository meri **Python learning journey** ka record hai. Har chapter me concepts ke saath practice code hai, taaki jo bhi Python seekhna chahta hai wo yahan se start kar sake.

Agar tu beginner hai, to chapters ko **order me** follow kar. Har ek chapter pichle wale pe build hota hai. 🧱

---

## 📚 Table of Contents

| # | Chapter | Kya seekhega |
|---|---------|--------------|
| 01 | [Variables & Data Types](#-01-variables--data-types) | Variables, int, float, str, bool, type casting |
| 02 | [Strings & Conditional Statements](#-02-strings--conditional-statements) | String methods, slicing, if / elif / else |
| 03 | [List & Tuple](#-03-list--tuple) | Ordered collections, indexing, methods |
| 04 | [Dictionary & Set](#-04-dictionary--set) | Key-value pairs, unique items, set operations |
| 05 | [Loops](#-05-loops) | for, while, break, continue, nested loops |
| 06 | [Functions & Recursion](#-06-functions--recursion) | def, arguments, return, lambda, recursion |
| 07 | [Input & Output](#-07-input--output) | input(), print(), formatting, file handling |
| 08 | [OOP in Python](#-08-oops-in-python--classes--objects) | Classes, objects, constructors, inheritance |

---

## 🧠 01. Variables & Data Types

Python ki foundation. Yahan se sab shuru hota hai.

- Variables kya hote hain aur naming rules
- Data types: `int`, `float`, `str`, `bool`, `complex`
- `type()` aur type casting
- Multiple assignment aur swapping

```python
name = "Harsh"
age = 20
is_coder = True

print(type(name), type(age), type(is_coder))
```

---

## ✂️ 02. Strings & Conditional Statements

Text ke saath khelna aur code ko decision lena sikhana.

- String indexing, slicing, aur important methods (`upper`, `lower`, `strip`, `replace`, `split`, `join`)
- f-strings
- `if`, `elif`, `else`
- Comparison aur logical operators (`and`, `or`, `not`)

```python
marks = 82

if marks >= 90:
    print("Topper 🏆")
elif marks >= 75:
    print("Great job 🔥")
else:
    print("Aur mehnat karni hai 💪")
```

---

## 📦 03. List & Tuple

Ek saath bahut saara data store karna.

- List creation, indexing, slicing
- `append`, `insert`, `remove`, `pop`, `sort`, `reverse`
- Tuple aur uski immutability
- List vs Tuple: kab kya use karna hai

```python
fruits = ["apple", "mango", "banana"]
fruits.append("orange")

coords = (10, 20)
```

---

## 🗂️ 04. Dictionary & Set

Fast lookup aur unique data ka kamaal.

- Dictionary: key-value pairs, `get`, `keys`, `values`, `items`, `update`
- Set: unique elements, `add`, `remove`
- Set operations: union, intersection, difference

```python
student = {"name": "Harsh", "course": "Python"}
unique_nums = {1, 2, 2, 3, 3}   # {1, 2, 3}
```

---

## 🔁 05. Loops

Ek kaam baar baar karwane ka smart tareeka.

- `for` loop aur `range()`
- `while` loop
- `break`, `continue`, `pass`
- Nested loops aur pattern printing

```python
for i in range(1, 6):
    print("⭐" * i)
```

---

## 🧩 06. Functions & Recursion

Code ko reusable aur clean banao.

- Function define aur call karna
- Arguments: positional, keyword, default, `*args`, `**kwargs`
- `return` statement
- Lambda functions
- Recursion (factorial, fibonacci)

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))   # 120
```

---

## ⌨️ 07. Input & Output

User se baat karna sikho.

- `input()` se data lena
- `print()` ke parameters (`sep`, `end`)
- String formatting
- Basic file handling (read / write)

```python
name = input("Tera naam? ")
print(f"Welcome, {name}! 😎")
```

---

## 🏗️ 08. OOPs in Python — Classes & Objects

Real programmer wali cheez yahan se shuru hoti hai.

- Class aur Object
- `__init__` constructor aur `self`
- Instance vs Class variables
- Methods
- Inheritance, Encapsulation, Polymorphism, Abstraction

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

## 🚀 How to Run

```bash
# 1. Repo clone kar
git clone https://github.com/hxrsh-exe404/Python.git

# 2. Folder me ja
cd Python

# 3. Koi bhi file run kar
python filename.py
```

> 💡 **Requirement:** Python 3.x installed hona chahiye. Check karne ke liye: `python --version`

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

## 🤝 Contribute

Koi galti mile ya improvement ka idea ho? 
1. Repo ko **fork** kar 🍴
2. Naya branch bana: `git checkout -b feature/cool-idea`
3. Changes commit kar: `git commit -m "Added cool stuff"`
4. Push kar aur **Pull Request** khol 🎉

---

## ⭐ Support

Agar yeh repo tere kaam aaya, to ek **star** zaroor de. Isse motivation milta hai aur aur bhi chapters aate rahenge! 🙌

---

<div align="center">

### Made with 💻 and ☕ by [Harsh](https://github.com/hxrsh-exe404)

*"Code likho, galti karo, seekho, repeat."* 🔁

</div>
