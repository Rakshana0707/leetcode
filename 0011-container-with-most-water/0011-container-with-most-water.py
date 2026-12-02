class Solution:
    def maxArea(self, h: list[int]) -> int:
        ''' maxarea=0
        for i in range(0,len(h)):
            for j in range(i+1, len(h)):
                l=min(h[j], h[i])
                b=j-i
                area=l*b
                if(area>maxarea):
                    maxarea=area
        return maxarea ''' 
        
        left=0
        right=len(h)-1
        maxarea=0
        while left<right:
            l=min(h[left],h[right])
            b=right-left
            area=l*b
            maxarea=max(area,maxarea)
            if h[left]>h[right]: right-=1
            else: left+=1
        return maxarea
