class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best_ending = nums[0]
        res = nums[0]
        for i in range( 1, len(nums)):
            num = max( nums[i] ,  nums[i] + best_ending)
            best_ending = num
            res = max(res , best_ending)
        return res        
            