#Approach 1
class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        s.reverse()
        return s

#Approach 2
class Solution:
    def reverseString(self, s: list[str]) -> None:
        l=0
        r=len(s)-1
        while l<r:
            s[r],s[l]=s[l],s[r]
            l+=1
            r-=1
        return s