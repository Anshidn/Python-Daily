# Question: Find the Most Frequently Occurring Word

# Write a Python program that takes a sentence as input and finds the word that appears the most number of times.

# sentence = "python is easy and python is powerful and python is popular"

sentence=input("Enter the sentence: ").lower().split()
dicto={}
for i in sentence:
    if i not in dicto:
        dicto[i]=1
    else:
        dicto[i]+=1
most_repeated=max(dicto)

print(f"This word {most_repeated} repeated by {dicto[most_repeated]} times")