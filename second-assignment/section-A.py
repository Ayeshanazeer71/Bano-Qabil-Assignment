
# Section A (Q1–Q12) 

# Q1 Print all file names in a given list of files.
files = ["report.pdf", "data.csv", "image.png", "notes.txt"]
for f in files:
    print(f)

# Q2 2. Print each student’s name from a list with roll numbers.
students = ["Ali", "Ayesha", "Sana", "Bilal"]
for roll, name in enumerate(students, start=1):
    print(f"Roll {roll}: {name}")

# Q3 Loop through an email list and print only those ending with `@gmail.com`.
emails = ["abc@gmail.com", "xyz@yahoo.com", "test@gmail.com"]
for e in emails:
    if e.endswith("@gmail.com"):
        print(e)

# Q4 Display all product prices from a list with “PKR” appended.
prices = [1500, 2500, 3000, 750]
for p in prices:
    print(f"{p} PKR")

# Q5 Loop through contacts and mask their phone number except last 4 digits.
contacts = ["03001234567", "03219876543", "03451239876"]
for c in contacts:
    masked = "*" * (len(c) - 4) + c[-4:]
    print(masked)

# Q6  Loop through a list of transactions and print those above 50,000 PKR.
transactions = [20000, 75000, 120000, 45000]
for t in transactions:
    if t > 50000:
        print(f"High Transaction: {t} PKR")

# Q7 Print all words from a sentence in reverse order.
sentence = "Python makes programming easy"
for w in reversed(sentence.split()):
    print(w)

# Q8 Loop through a shopping cart and print “Out of stock” if quantity = 0.
cart = [{"item": "Shirt", "qty": 2}, {"item": "Shoes", "qty": 0}]
for p in cart:
    if p["qty"] == 0:
        print(f"{p['item']}: Out of stock")
    else:
        print(f"{p['item']}: {p['qty']} available")

# Q9 Print all pending tasks from a to-do list.
tasks = [{"task": "Homework", "status": "pending"},
         {"task": "Cleaning", "status": "done"}]
for t in tasks:
    if t["status"] == "pending":
        print("Pending:", t["task"])

# Q10 Print first 5 notifications from a list.
notifications = ["Msg1", "Msg2", "Msg3", "Msg4", "Msg5", "Msg6"]
for n in notifications[:5]:
    print(n)

"""
Q11 - Interview: Difference between `for item in list` and `for i in range(len(list))`
- for item in list: directly values milte hain (Pythonic, easy).
- for i in range(len(list)): index ke zariye access karte hain.
Best Practice: use for item unless index zaroori ho.
"""
fruits = ["apple", "banana", "mango"]
for f in fruits:
    print(f)  # direct values
for i in range(len(fruits)):
    print(i, fruits[i])  # index + value

"""
Q12 - Interview: How Python handles iterators internally in for loop?
- for loop internally iterator banata hai (iter(obj)).
- next() call hota hai har iteration pe.
- Jab khatam hota hai -> StopIteration.
"""
nums = [10, 20, 30]
it = iter(nums)
print(next(it))
print(next(it))
print(next(it))
# next(it) -> StopIteration
