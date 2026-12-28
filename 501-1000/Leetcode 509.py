#Approach 1
class Solution:
    def fib(self, n: int) -> int:
        if n==0:
            return n
        if n==1:
            return n
        else:
            return self.fib(n-1)+self.fib(n-2)


#Approach 2
class Solution:
    def fib(self, n: int) -> int:
        if n<=1:
            return n
        a=0
        b=1
        for i in range(2,n+1):
            c=a+b
            a=b
            b=c
        return b

        