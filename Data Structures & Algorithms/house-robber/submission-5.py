class Solution:
    def rob(self, nums: List[int]) -> int:
        prev1 = prev2 = 0

        for val in nums:
            currVal= max(prev2 + val, prev1)
            prev2 = prev1
            prev1 = currVal
        return prev1