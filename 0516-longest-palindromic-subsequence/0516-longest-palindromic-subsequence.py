class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        t2=s[::-1]
        row = len(s)
        col=len(t2)
        dp=[[0]*(col+1) for _ in range(row+1)]
        for i in range(row -1, -1, -1):
            for j in range(col -1, -1, -1):
                if s[i] == t2[j]:
                    dp[i][j] = 1+dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])
        return dp[0][0]


        