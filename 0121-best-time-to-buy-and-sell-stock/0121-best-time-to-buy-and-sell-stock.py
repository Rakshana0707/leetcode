class Solution:
    def maxProfit(self, p: list[int]) -> int:
        '''maxp = 0
        for i in range(0, len(p)):
            for j in range(i+1, len(p)):
                pro = p[j] - p[i]
                if(pro>max):
                    max=pro *Time Exceeds*
        print(max) '''

        buy=p[0]
        maxp=0
        for i in range(1, len(p)):
            if(buy>p[i]):
                buy=p[i]
            if(p[i]-buy > maxp):
                maxp=p[i]-buy
        return maxp