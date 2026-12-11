# Question: Check if an array has two elements whose sum is even.
# inp: [5,7,3,8,2,9]
# out: True 
# explanation : 5+7 is even
nums=[5,7,3,8,2,9]
out=False
for i in range(len(nums)):
    for j in range(1,len(nums)):
        if (nums[i] + nums[j])%2==0:
            out=True
            break
    else:
        out=False
print(out)