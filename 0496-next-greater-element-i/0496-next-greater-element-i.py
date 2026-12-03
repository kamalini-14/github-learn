class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l=[]
        for i in nums1:
            f=0
            j=nums2.index(i)
            for a in range(j,len(nums2)):
                if nums2[a]>i:
                    f=1
                    l.append(nums2[a])
                    break
            if not f:
                l.append(-1)
        return l