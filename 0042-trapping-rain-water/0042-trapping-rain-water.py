class Solution:
    def trap(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        lmax=height[left]
        rmax=height[right]
        water=0
        while(left<right):
            if lmax<rmax:
                left+=1
                lmax=max(lmax, height[left])
                water+=lmax-height[left]
            else:
                right-=1
                rmax=max(rmax, height[right])
                water+=rmax-height[right]
        return water