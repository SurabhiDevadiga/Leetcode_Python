#Approach-1
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        freq=[0]*26
        for i in range(len(s)):
        
            freq[ord(s[i])-ord('a')]+=1
            freq[ord(t[i])-ord('a')]-=1
        for j in range(len(freq)):
            if freq[j]!=0:
                return False
        return True

#Apprach -2
import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s)==Counter(t)