# The prime factors of 13_195 are 5, 7, 13 and 29.
# What is the largest prime factor of the number 600_851_475_143
#Value = 600_851_475_143

#for i in range(1, Value):
#    if Value%i==0:
#        print(i)
#        Value/=i
#    if Value==1:
#        break

target = 8
nums = [12, 2, 1231231, 123, 5, 4, 56, 4]
for i in nums:
    #print(i)
    if target-i in nums:
        print(nums.index(i), nums.index(target-i))