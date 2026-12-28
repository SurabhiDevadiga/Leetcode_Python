#Approach 1
class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        count=0
        for i in range(1,min(a,b)+1):
            if a%i==0 and b%i==0:
                count+=1
        return count
        
#Approach2
import math

class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        n = math.gcd(a, b)
        count = 0

        for i in range(1, n + 1):
            if n % i == 0:
                count += 1

        return count