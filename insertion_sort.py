nums = [7, 4, 2, 1, 8]

for i in range(1, len(nums)): # 1-len(nums)(5)
    key = nums[i] #key=4
    j = i - 1 #j is element before the i
    
    
    
    while j >= 0 and nums[j] > key:
        nums[j + 1] = nums[j]
        j -= 1
    nums[j + 1] = key

print(nums)
