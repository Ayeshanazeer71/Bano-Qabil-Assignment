
# Section C (Q23–Q34) 
 # Q23 Print all seat numbers in cinema (Rows A–C, Seats 1–5 → A1, A2...).
rows = ["A", "B", "C"]
for r in rows:
    for s in range(1, 6):
        print(f"{r}{s}", end=" ")
    print()
 
# Q24  Generate all shirt–pant combinations from 2 lists.
shirts = ["Red", "Blue"]
pants = ["Black", "White"]

for sh in shirts:
    for pa in pants:
        print(f"{sh} Shirt + {pa} Pant")
 
# Q25 Print every minute from 12:00 → 12:10.
for minute in range(0, 11):
    print(f"12:{minute:02d}")
 
# Q26 Nested loop to show timetable: Days 1–3, Slots Morning/Evening.
days = [1, 2, 3]
slots = ["Morning", "Evening"]

for d in days:
    for s in slots:
        print(f"Day {d} - {s}")
 
# Q27 Print seating chart for bus (Rows 1–3, Seats A–D).
rows = [1, 2, 3]
seats = ["A", "B", "C", "D"]

for r in rows:
    for s in seats:
        print(f"Row {r}{s}", end=" ")
    print()
 
# Q28 Print a Tic-Tac-Toe 3×3 board.
for i in range(3):
    for j in range(3):
        print("X", end=" ")
    print()
 
# Q29 Print a star pyramid pattern.
for i in range(1, 6):
    print(" " * (5 - i) + "*" * (2*i - 1))

# Q30 Nested loop to find all team pairs from player list.
players = ["Ali", "Sara", "John"]

for i in range(len(players)):
    for j in range(i+1, len(players)):
        print(players[i], "vs", players[j])
 
# Q31 Generate full multiplication tables from 2–5.
for i in range(2, 6):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    print()
 
# Q32 Print shopping categories and their products.
categories = {
    "Fruits": ["Apple", "Banana"],
    "Drinks": ["Water", "Juice"]
}

for cat, items in categories.items():
    print(cat + ":")
    for it in items:
        print(" -", it)

"""
Q33 - Interview: Time complexity of nested loops?
- Agar ek loop dusre ke andar hai to time complexity multiply hoti hai.
- Example: for i in n, for j in m => O(n*m)

Best Practice: Avoid unnecessary nested loops.
"""
for i in range(2):
    for j in range(3):
        print(i, j)
 
"""
Q34 - Interview: When replace nested loops with list comprehensions?
- Jab code simple aur read-friendly ban sakta ho.
- Example: Flatten list with comprehension instead of nested loops.
"""
nested = [[1, 2], [3, 4]]
flat = [x for sub in nested for x in sub]
print(flat)