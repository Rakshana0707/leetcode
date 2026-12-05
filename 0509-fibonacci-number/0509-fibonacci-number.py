class Solution:
    def fib(self, n: int) -> int:
        if n==0 or n==1: #Dynamic Programming
            return n
        dp = [0]*(n+1)
        dp[0]=0
        dp[1]=1
        for i in range(2, n+1):
            dp[i]=dp[i-1]+dp[i-2]
        return dp[n]
        
        
''' 
        a=0
        b=1
        c=0
        if n<=1:
            return n
        for i in range(2,n+1):
            c=a+b
            a=b
            b=c
        return c
'''

        