
# Section F (Q59–Q70) 
#  59. Remove duplicate characters from string (no set).
text = "programming"
result = ""
for ch in text:
    if ch not in result:
        result += ch
print(result)


# 60. Find first non-repeated character in string.
s = "aabbcde"
for ch in s:
    if s.count(ch) == 1:
        print("First non-repeated:", ch)
        break


# 61. Rotate string left (abc → bca).
word = "abc"
rotated = word[1:] + word[0]
print(rotated)


# 62. Compress string (aaabb → a3b2).
s = "aaabb"
compressed = ""
count = 1
for i in range(1, len(s)):
    if s[i] == s[i - 1]:
        count += 1
    else:
        compressed += s[i - 1] + str(count)
        count = 1
compressed += s[-1] + str(count)
print(compressed)


# 63. Reverse words in sentence without slicing.
sentence = "I love Python"
words = sentence.split()
reversed_words = []
for w in words:
    rev = ""
    for ch in w:
        rev = ch + rev
    reversed_words.append(rev)
print(" ".join(reversed_words))


# 64. Count uppercase vs lowercase letters.
s = "Hello World"
upper = lower = 0
for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Upper:", upper, "Lower:", lower)


# 65. Validate password (min 8 chars, at least 1 digit).
pwd = "mypassword1"
if len(pwd) >= 8 and any(ch.isdigit() for ch in pwd):
    print("Valid password")
else:
    print("Invalid password")


# 66. Find duplicate words in paragraph.
text = "this is a test this is only a test"
words = text.split()
duplicates = []
for w in words:
    if words.count(w) > 1 and w not in duplicates:
        duplicates.append(w)
print("Duplicates:", duplicates)


# 67. Count frequency of vowels.
s = "education"
vowels = "aeiou"
freq = {}
for ch in s:
    if ch in vowels:
        freq[ch] = freq.get(ch, 0) + 1
print(freq)


# 68. Check if two strings are anagrams.
s1, s2 = "listen", "silent"
if sorted(s1) == sorted(s2):
    print("Anagrams")
else:
    print("Not anagrams")


# 69. Interview Q: Difference between immutable (string, tuple) vs mutable (list, dict)?
"""
Immutable objects (like string, tuple) cannot be changed after creation.
Mutable objects (like list, dict) can be modified without creating a new object.
Example: You can append to a list, but you cannot change a string's character directly.
"""


# 70. Interview Q: Why strings are immutable in Python?
"""
Strings are immutable because:
1. They are used widely as keys in dictionaries (immutability ensures consistency).
2. It makes memory management and caching more efficient.
3. Safer for multi-threading, since value can’t be changed accidentally.
"""