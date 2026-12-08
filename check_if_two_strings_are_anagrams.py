# Today's question: Check if two strings are anagrams.

# Inp : s1 = "Silent", s2 = "Listen"

# Inp : s1 = "Hey", s2 = "Hi"

word1=list(input("Enter first word :").lower())
word2=list(input("Enter second word :").lower())
print(word1)
for i in range(len(word1)):
    for j in range(i+1,len(word1)):
        if ord(word1[i])>ord(word1[j]):
            word1[i], word1[j] =word1[j], word1[i]

word1="".join(word1)


for k in range(len(word2)):
    for l in range(k+1,len(word2)):
        if ord(word2[k])>ord(word2[l]):
            word2[k], word2[l] =word2[l], word2[k]
word2="".join(word2)

print(word1 == word2)
