# Python Q&A (Q1–Q50)
# Variables & Data Types (Q1–Q10)

# Q1. Create a variable student_name, assign your name, and print its type.

student_name = "Ayesha"
print(type(student_name))  # <class 'str'>


# Q2. Store your age in a variable. Multiply it by 2 and print the result.

age = 18
print(age * 2)  


# Q3. Create three variables with an integer, a string, and a float. Print their types.

a = 10
b = "Hello"
c = 5.5
print(type(a), type(b), type(c))


# Q4. Convert the integer 55 to a string and concatenate with " is a number".

num = 55
print(str(num) + " is a number")


# Q5. Input two numbers, print their sum and the type of the result.

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
result = x + y
print(result, type(result))


# Q6. Assign a = "5" (string) and b = 3. Add them correctly and explain the result.

a = "5"
b = 3
print(int(a) + b)  # 8 (string converted to int)


# Q7. Swap values of two variables without a third variable.

x, y = 5, 10
x, y = y, x
print(x, y)  # 10 5


# Q8. What is the type and output of: result = 3 + 4.0 + True?

result = 3 + 4.0 + True
print(result, type(result))  # 8.0 <class 'float'>


# Q9. Input a float number and print if it’s an integer (without using int()).

n = float(input("Enter number: "))
print(n.is_integer())


# Q10. Use isinstance() to check whether an input is float or integer.

val = eval(input("Enter value: "))
print(isinstance(val, float), isinstance(val, int))

# Conditions (Q11–Q20)

# Q11. Check if a number is positive, negative, or zero.

n = int(input())
if n > 0: print("Positive")
elif n < 0: print("Negative")
else: print("Zero")


# Q12. Input marks; print "Passed" if ≥50, else "Failed".

marks = int(input())
print("Passed" if marks >= 50 else "Failed")


# Q13. Find the largest of three numbers using if/elif/else.

a, b, c = 10, 20, 15
if a >= b and a >= c: print(a)
elif b >= a and b >= c: print(b)
else: print(c)


# Q14. Input age. Print: Child (age <13), Teen (13–19), Adult (20+).

age = int(input())
if age < 13: print("Child")
elif age <= 19: print("Teen")
else: print("Adult")


# Q15. Check whether a number is even or odd using %.

n = int(input())
print("Even" if n % 2 == 0 else "Odd")


# Q16. Input two subjects' marks. Print: “Both Passed”, “One Passed”, or “None Passed”.

m1, m2 = 40, 70
if m1 >= 50 and m2 >= 50: print("Both Passed")
elif m1 >= 50 or m2 >= 50: print("One Passed")
else: print("None Passed")


# Q17. Classify a triangle as Equilateral, Isosceles, or Scalene.

a, b, c = 5, 5, 5
if a == b == c: print("Equilateral")
elif a == b or b == c or a == c: print("Isosceles")
else: print("Scalene")


# Q18. Input a number. Print "Fizz", "Buzz", or "FizzBuzz".

n = int(input())
if n % 3 == 0 and n % 5 == 0: print("FizzBuzz")
elif n % 3 == 0: print("Fizz")
elif n % 5 == 0: print("Buzz")


# Q19. Input temperature. Print: Freezing, Cold, Moderate, Hot.

t = int(input())
if t < 0: print("Freezing")
elif t <= 15: print("Cold")
elif t <= 30: print("Moderate")
else: print("Hot")


# Q20. Validate username and password.

u = input("Username: ")
p = input("Password: ")
if len(u) >= 5 and any(ch.isdigit() for ch in p) and any(not ch.isalnum() for ch in p):
    print("Valid")
else:
    print("Invalid")

# Lists (Q21–Q27)

# Q21. Create a list of 5 favorite fruits. Print the 3rd fruit.

fruits = ["Apple", "Mango", "Banana", "Orange", "Grapes"]
print(fruits[2])


# Q22. Add a new fruit to the end. Print updated list.

 # Fruits list
fruits = ["Apple", "Banana", "Mango"]

# Add new fruit to the end
fruits.append("Orange")

# Print updated list
print("Updated Fruits List:", fruits)



# Q23. Remove the 2nd item. Print the list.

 # Fruits list
fruits = ["Apple", "Banana", "Mango", "Orange"]

# Remove 2nd item (index 1, because indexing starts from 0)
fruits.pop(1)

# Print updated list
print("Updated Fruits List:", fruits)



# Q24. Sort the list alphabetically and print it.

# Fruits list
fruits = ["Mango", "Apple", "Orange", "Banana"]

# Sort alphabetically
fruits.sort()

# Print sorted list
print("Alphabetically Sorted Fruits List:", fruits)

# Q25. Replace all even numbers in a list with "Even".

 # Numbers list
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# Replace even numbers with "Even"
numbers = ["Even" if num % 2 == 0 else num for num in numbers]

# Print updated list
print("Updated List:", numbers)



# Q26. Function that returns unique elements.

def unique(lst):
    return list(set(lst))
print(unique([1, 2, 2, 3, 1]))


# Q27. Sort a list of words by word length.

words = ["cat", "apple", "dog", "banana"]
print(sorted(words, key=len))

# Tuples (Q28–Q32)

# Q28. Create a tuple of 5 countries. Try changing the 2nd country.

 # Create a tuple of 5 countries
countries = ("Pakistan", "India", "China", "Japan", "Nepal")

# Print original tuple
print("Original tuple:", countries)

# Try changing the 2nd country
try:
    countries[1] = "Bangladesh"   # Indexing starts at 0
except TypeError as e:
    print("Error:", e)



# Q29. Print the last two countries using slicing.

 # Create a tuple of countries
countries = ("Pakistan", "India", "China", "Japan", "Nepal")

# Get the last two countries using slicing
last_two = countries[-2:]

# Print result
print("Last two countries:", last_two)



# Q30. Count how many times "Pakistan" appears in a tuple.

 # Create a tuple
countries = ("Pakistan", "India", "China", "Pakistan", "Nepal", "Pakistan")

# Count how many times "Pakistan" appears
count = countries.count("Pakistan")

# Print result
print('"Pakistan" appears', count, "times in the tuple.")


# Q31. Add 6 to the list inside the tuple.

t = (1, 2, 3, [4, 5])
t[3].append(6)
print(t)  # Allowed because list is mutable


# Q32. Convert tuple (1, 2, 3) to string "1-2-3".

t = (1, 2, 3)
print("-".join(map(str, t)))

# Dictionaries (Q33–Q38)

# Q33. Create dictionary student with keys.

student = {"name": "Ayesha", "age": 20, "grade": "A"}
print(student.items())


# Q34. Add new key subject.

student["subject"] = "Math"
print(student)


# Q35. Search for a key. If found, print the value.

key = "age"
if key in student:
    print(student[key])


# Q36. Dictionary of 3 students → average.

students = {"Ali": 60, "Sara": 80, "Omar": 70}
print(sum(students.values()) / len(students))


# Q37. Affordable items with budget.

budget = 100
items = {"Pen": 20, "Book": 90, "Bag": 150}
print([i for i, p in items.items() if p <= budget])


# Q38. Print students scoring ≥50 and count failures.

marks = {"Ali": 45, "Sara": 70, "Shayan": 65, "Osama": 30}
passed = [s for s, m in marks.items() if m >= 50]
failed = len(marks) - len(passed)
print("Passed:", passed, "Failed:", failed)

# Interview & Conceptual (Q39–Q50)

# Q39. Difference between mutable and immutable types.

"Mutable: can change (list, dict)."

"Immutable: cannot change (str, tuple)."

# Q40. Difference between is and ==.

"is → identity (same object)."
"== → equality of values."

# Q41. Can you change values in a tuple? Why or why not?

"No, because tuples are immutable."

# Q42. Explain how elif works. Can it exist without if?

"elif = else if. It must follow an if."

# Q43. Accessing a non-existent dictionary key?

"Gives KeyError. Use dict.get(key) to avoid"

# Q44. Why are strings immutable in Python?

"Safe, memory-efficient, and hashable for dict keys."

# Q45. Difference between list.copy() and =.

a = [1, 2]
b = a
c = a.copy()
a.append(3)
print(b)  # changes
print(c)  # no change


# Q46. Can a tuple contain mutable items?

t = (1, [2, 3])
t[1].append(4)
print(t)


# Q47. Difference of in in list vs dictionary.

"In list → checks values."

"In dict → checks keys."

# Q48. Shallow copy vs deep copy.

import copy
lst = [[1, 2], [3, 4]]
shallow = lst.copy()
deep = copy.deepcopy(lst)
lst[0][0] = 99
print(shallow, deep)


# Q49. Output of:

x = [1, 2, 3]
y = x
y.append(4)
print(x)  # [1, 2, 3, 4]