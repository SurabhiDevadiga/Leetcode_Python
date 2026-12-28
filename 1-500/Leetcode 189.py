#Approach 1
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        for i in range(k):
            last=nums.pop()
            nums.insert(0,last)


#Approach 2
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k=k%len(nums)
        nums.reverse()
        nums[:k]=reversed(nums[:k])
        nums[k:]=reversed(nums[k:])
