# Section B (Q13–Q22)

# Q13 Keep asking user for password until it matches `"secure123"`.
password = ""
while password != "secure123":
    password = input("Enter password: ")
print("Access Granted ✅")

# Q14 ATM PIN check with max 3 attempts.
correct_pin = "1234"
attempts = 0
while attempts < 3:
    pin = input("Enter ATM PIN: ")
    if pin == correct_pin:
        print("PIN Accepted ")
        break
    else:
        print("Incorrect ")
        attempts += 1
else:
    print("Card Blocked ")

# Q15 Simulate downloading progress `[### ] 30%`.
progress = 0
while progress <= 100:
    print(f"[{'#'*(progress//10):<10}] {progress}%")
    progress += 10

# Q16 While loop to collect student marks until “done” entered.
marks = []
while True:
    entry = input("Enter mark (or 'done'): ")
    if entry.lower() == "done":
        break
    marks.append(int(entry))
print("All Marks:", marks)

# Q17 Keep looping until internet connection = True.
internet = False
while not internet:
    print("Checking internet...")
    internet = True  # simulate connected
print("Connected ")

# Q18 While loop for chatbot (keep asking until user types “bye”).
while True:
    msg = input("You: ")
    if msg.lower() == "bye":
        print("Chatbot: Goodbye ")
        break
    print("Chatbot: I heard you say", msg)

# Q19  While loop for traffic light simulation.
lights = ["Red", "Green", "Yellow"]
i = 0
while i < len(lights):
    print("Light:", lights[i])
    i += 1

# Q20 Simulate a taxi meter counting distance.
distance = 0
while distance < 10:
    print(f"Distance: {distance} km")
    distance += 1
print("Reached Destination 🚖")

"""
Q21 - Interview: Difference between while loop and do-while loop?
- while: condition pehle check hota hai (run 0 ya zyada times).
- do-while: pehle run hota hai, baad me check hota hai (at least 1 bar).
Python me do-while nahi hota, but simulate karte hain while True + break se.
"""
x = 0
while True:
    print(x)
    x += 1
    if x >= 3:
        break

"""
Q22 - Interview: What happens if while loop condition is always True?
- Infinite loop ban jata hai, program rukta nahi.
- Solution: break ya condition update karna.
"""
count = 0
while True:
    print("Running", count)
    count += 1
    if count == 3:
        break