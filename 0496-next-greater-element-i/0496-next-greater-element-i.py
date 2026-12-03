class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        map={}
        for i in range(0, len(nums2)):
            while(len(stack)!=0 and nums2[i] > stack[-1]):
                map[stack[-1]]=nums2[i]
                stack.pop()
            stack.append(nums2[i])
        for i in range(0, len(nums1)):
            if nums1[i] not in map:
                map[nums1[i]]=-1
        res=[0]*len(nums1)
        for i in range(len(res)):
            res[i]=map[nums1[i]]
        return res