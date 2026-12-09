# Question 1: Check if a string is Palindrome

word=input("Enter the word: ").lower()
rev_word=""

for i in word:
    rev_word = i + rev_word

if word == rev_word:
    print(f"It is Palidrome: {word}")
else:
    print(f"It is not Palindrome: {word}")
    