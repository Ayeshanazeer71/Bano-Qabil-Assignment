
# Section E (Q47–Q58) 
# 47. Loop through employee salaries, print only above average.
salaries = [30000, 50000, 70000, 90000]
avg_salary = sum(salaries) / len(salaries)
for salary in salaries:
    if salary > avg_salary:
        print(salary)


# 48. Loop through list of student grades, print pass/fail.
grades = [45, 80, 32, 90]
for g in grades:
    if g >= 50:
        print(g, "Pass")
    else:
        print(g, "Fail")


# 49. Remove duplicates from list manually (without set).
nums = [1, 2, 2, 3, 4, 4, 5]
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print(unique)


# 50. Flatten a nested list using loop.
nested = [[1, 2], [3, 4], [5]]
flat = []
for sub in nested:
    for val in sub:
        flat.append(val)
print(flat)


# 51. Loop to validate email addresses (must contain @).
emails = ["user@gmail.com", "testmail.com", "info@yahoo.com"]
for email in emails:
    if "@" in email:
        print(email, "Valid")
    else:
        print(email, "Invalid")


# 52. Count number of urgent messages in chat logs.
messages = ["hello", "urgent: call me", "meeting", "urgent: report"]
count = 0
for msg in messages:
    if "urgent" in msg.lower():
        count += 1
print("Urgent messages:", count)


# 53. Loop to show only Pakistani contacts (+92).
contacts = ["+923001234567", "+918888888888", "+923451111111"]
for c in contacts:
    if c.startswith("+92"):
        print("Pakistani:", c)


# 54. Simulate inventory reduction when order placed.
inventory = {"apple": 10, "banana": 5}
orders = ["apple", "banana", "apple"]
for o in orders:
    if o in inventory and inventory[o] > 0:
        inventory[o] -= 1
print(inventory)


# 55. Loop through doctor profiles and print specialists only.
doctors = [{"name": "Ali", "specialist": True},
           {"name": "Sara", "specialist": False}]
for d in doctors:
    if d["specialist"]:
        print("Specialist:", d["name"])


# 56. Loop through dictionary of courses per student.
courses = {"Ayesha": ["Math", "English"],
           "Ali": ["Science", "History"]}
for student, crs in courses.items():
    print(student, "has courses:", crs)


# 57. Interview Q: How do you iterate over both keys and values in dictionary?
"""
We use .items() method to get both key and value together.
This is better than looping only keys.
"""
data = {"a": 1, "b": 2}
for k, v in data.items():
    print(k, v)


# 58. Interview Q: How to break out of multiple nested loops in Python?
"""
We use a flag or function return to exit nested loops.
break only exits one loop, not all.
"""
found = False
matrix = [[1, 2], [3, 4]]
for row in matrix:
    for val in row:
        if val == 3:
            print("Found:", val)
            found = True
            break
    if found:
        break
