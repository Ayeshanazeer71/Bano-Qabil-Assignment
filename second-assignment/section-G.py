
# Section G  Lambda Functions (Real-Life + Interview Qs)

# 71. Lambda to check even/odd.
check_even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print(check_even_odd(5))


# 72. Lambda with map() → double numbers.
nums = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, nums))
print(doubled)


# 73. Lambda with filter() → select emails ending with `.edu`.
emails = ["abc@gmail.com", "xyz@uni.edu", "test@school.edu"]
edu_emails = list(filter(lambda e: e.endswith(".edu"), emails))
print(edu_emails)


# 74. Lambda with reduce() → product of list.
from functools import reduce
nums = [2, 3, 4]
product = reduce(lambda x, y: x * y, nums)
print(product)


# 75. Lambda to extract first character of each word.
sentence = "Hello World Python"
first_chars = list(map(lambda w: w[0], sentence.split()))
print(first_chars)


# 76. Lambda to sort employees by salary.
employees = [("Ali", 40000), ("Sara", 60000), ("Ahmed", 50000)]
sorted_emps = sorted(employees, key=lambda e: e[1])
print(sorted_emps)


# 77. Lambda to filter only premium users.
users = [{"name": "Ali", "type": "free"}, {"name": "Sara", "type": "premium"}]
premium_users = list(filter(lambda u: u["type"] == "premium", users))
print(premium_users)


# 78. Lambda with sorted() → sort by last name.
names = ["Sara Khan", "Ali Raza", "Ahmed Zafar"]
sorted_names = sorted(names, key=lambda n: n.split()[-1])
print(sorted_names)


# 79. Lambda to format phone numbers.
phones = ["03123456789", "03001234567"]
formatted = list(map(lambda p: "+92-" + p[1:], phones))
print(formatted)


# 80. Lambda to filter all `.jpg` files.
files = ["pic.jpg", "doc.pdf", "image.jpg", "data.csv"]
jpg_files = list(filter(lambda f: f.endswith(".jpg"), files))
print(jpg_files)


# 81. Interview Q: Difference between lambda and def function?
"""
Lambda functions:
- Small, anonymous, one-line functions.
- Used mainly with map, filter, reduce, sorted.
Def functions:
- Named, reusable, can have multiple lines and complex logic.
"""


# 82. Interview Q: Limitations of lambda functions?
"""
Limitations:
1. Single expression only (no loops, multiple statements).
2. Harder to read in complex logic.
3. Cannot have annotations or docstrings.
Best practice → Use lambda for short, simple tasks; def for bigger logic.
"""