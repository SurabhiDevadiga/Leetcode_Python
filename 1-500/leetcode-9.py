#Approach 1
class Solution:
    def isPalindrome(self, x: int) -> bool:
        temp=x
        rev=0
        while x>0:
            l=x%10
            rev=rev*10+l
            x=x//10
        if temp==rev:
            return True
        else:
            return False
#Approach 2
class Solution:
    def isPalindrome(self, x: int) -> bool:
        s=str(x)
        v=s[::-1]
        return v==s
#Approach 3
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0 or (x%10==0 and x!=0):
            return False
        reversehalf=0
        while x>reversehalf:
            reversehalf=reversehalf*10+x%10
            x=x//10
        return x==reversehalf or x==reversehalf//10