#Approach 1
class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        for i in range(len(s)):
            if s.count(s[i])==1:
                return i
        return -1


#Approach 2

class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1

        for i in range(len(s)):
            if freq[s[i]]==1:
                return i
        return -1


#Approach 3
class Solution:
    def firstUniqChar(self, s: str) -> int:
        listt=[0] * 26
        for i in range(len(s)):
            listt[ord(s[i])-ord('a')]+=1
        for i in range(len(s)):
            if listt[ord(s[i])-ord('a')]==1:
                return i
        return -1