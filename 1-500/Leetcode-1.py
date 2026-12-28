#Approch 1
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
         for i in range(len(nums)):
             for j in range(i+1,len(nums)):
                 if nums[i]+nums[j]==target:
                     return i,j


#Approach 2
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen={}
        for num in range(len(nums)):
                    val=target-nums[num]
                    if val in seen:
                        return[seen[val],num]
                    seen[nums[num]]=num
