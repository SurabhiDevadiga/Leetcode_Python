#Approach 1
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s)!=len(goal):
            return False
        concat=s+s
        if goal in concat:
            return True
        return False
#Approach 2
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s)!=len(goal):
            return False
        for i in range(len(s)):
            v=s[i:]+s[:i]
            if v==goal:
                return True
        return False
