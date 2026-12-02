class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        from itertools import permutations
        l=[]
        for p in itertools.permutations(nums):
            l.append(p)
        return l