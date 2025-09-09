
# Section A (Q35–Q46) 
# Q35  Function to count how many `.pdf` files are in a list.
def count_pdfs(files):
    count = 0
    for f in files:
        if f.endswith(".pdf"):
            count += 1
    return count

print(count_pdfs(["a.pdf", "b.txt", "c.pdf"]))
 
# Q36  Function to check username availability.
def check_username(users, new_user):
    return new_user not in users

print(check_username(["Ali", "Sara"], "Sara"))  # False
 
# Q37  Function to return longest word in a sentence.
def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len)

print(longest_word("Python makes programming easy"))
 
# Q38 Function that checks if string is palindrome using loop.
def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]

print(is_palindrome("Level"))
 
# Q39 Function that prints multiplication table. 
def table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")

table(5)
 
# Q40  Function to simulate dice roll until 6 appears.
import random
def dice_roll():
    roll = 0
    while roll != 6:
        roll = random.randint(1, 6)
        print("Rolled:", roll)

dice_roll()
 
# Q41  Function to filter products under given price.
def filter_products(products, price_limit):
    result = []
    for p in products:
        if p < price_limit:
            result.append(p)
    return result

print(filter_products([100, 200, 500, 50], 200))
 
# Q42  Function that masks all passwords in list.
def mask_passwords(passwords):
    return ["*"*len(p) for p in passwords]

print(mask_passwords(["abc", "hello123"]))
 
# Q43  Function to count frequency of words in sentence.
def word_frequency(sentence):
    freq = {}
    for w in sentence.split():
        freq[w] = freq.get(w, 0) + 1
    return freq

print(word_frequency("this is a test this is"))
 
# Q44 Function to extract hashtags from social media post.
def extract_hashtags(post):
    tags = []
    for w in post.split():
        if w.startswith("#"):
            tags.append(w)
    return tags

print(extract_hashtags("Loving #Python and #Coding"))
 
"""
Q45 - Interview: Difference between return and print in functions?
- print(): sirf output dikhata hai screen par.
- return: value ko function se bahar bhejta hai.
Best practice: return use karo agar value ko aage use karna hai.
"""
def add(a, b):
    return a + b

print(add(2, 3))  # function value return karta hai
 
"""
Q46 - Interview: Can functions in Python return multiple values?
- Haan, tuple ya list form me multiple values return karte hain.
"""
def student_info():
    return "Ali", 20, "BSCS"

name, age, degree = student_info()
print(name, age, degree)