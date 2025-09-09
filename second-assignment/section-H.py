# Section H List Comprehension (Real-Life + Interview Qs)

# 83. Generate roll numbers [BSE-1, BSE-2, ..., BSE-50].
roll_numbers = [f"BSE-{i}" for i in range(1, 51)]
print(roll_numbers)


# 84. Extract vowels from string.
s = "Education"
vowels = [ch for ch in s if ch.lower() in "aeiou"]
print(vowels)


# 85. Get only words starting with “S” from list.
words = ["School", "Python", "Summer", "Code"]
s_words = [w for w in words if w.startswith("S")]
print(s_words)


# 86. Flatten nested list using comprehension.
nested = [[1, 2], [3, 4], [5, 6]]
flat = [num for sub in nested for num in sub]
print(flat)


# 87. Create dictionary {word: length} from list of words.
words = ["apple", "banana", "kiwi"]
word_dict = {w: len(w) for w in words}
print(word_dict)


# 88. Extract domain names from emails.
emails = ["ali@gmail.com", "sara@uni.edu", "test@yahoo.com"]
domains = [e.split("@")[1] for e in emails]
print(domains)


# 89. Create list of even numbers from 1–100.
evens = [i for i in range(1, 101) if i % 2 == 0]
print(evens)


# 90. Filter transactions above 100,000 PKR.
transactions = [50000, 150000, 25000, 200000]
high = [t for t in transactions if t > 100000]
print(high)


# 91. Extract hashtags from tweets.
tweet = "Loving #Python and #AI projects"
hashtags = [w for w in tweet.split() if w.startswith("#")]
print(hashtags)


# 92. List comprehension for seat numbers A1–C5.
seats = [row + str(num) for row in "ABC" for num in range(1, 6)]
print(seats)


# 93. Interview Q: When to prefer list comprehension over loops?
"""
List comprehensions are preferred when:
1. You want to create a new list in a single line.
2. Code readability and compactness is important.
But → for complex logic, normal loops are clearer.
"""


# 94. Interview Q: Can list comprehensions replace map/filter?
"""
Yes, mostly:
- [x*2 for x in list] is same as map.
- [x for x in list if condition] is same as filter.
But map/filter can be faster with built-in functions.
Best practice → Use list comprehension for readability, 
map/filter when applying existing functions.
"""