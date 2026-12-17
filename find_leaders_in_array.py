# Question: Find the Leaders in an Array
# An element in an array is called a leader if it is greater than all the elements to its right.

# Write a Python program to find all the leaders in a given list.

numbers = list(map(int, input("Enter list elements separated by space: ").split()))
out=[]
for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        if numbers[i] < numbers[j]:
            break
    else:
        out.append(numbers[i])
print(out)
    