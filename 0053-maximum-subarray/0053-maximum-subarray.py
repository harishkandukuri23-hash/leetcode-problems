class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr=0
        max_=float("-inf")
        for i in nums:
            curr=max(i,i+curr)
            max_=max(max_,curr)
        return max_