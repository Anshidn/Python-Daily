#  Find the first non-repeating character in a string

word=input("Enter the Word: ").lower()
out={}
for i in word:
    if i in out:
        out[i]+=1
    else:
        out[i]=1

for i in word:
    if out[i] == 1:
        print(i)
        break