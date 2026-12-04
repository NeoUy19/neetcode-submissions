class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        prev1 = prev2 = bestA = 0
        for val in nums[:-1]: #everything up to last home
            highestVal = max(prev1, prev2 + val)
            prev2 = prev1
            prev1 = highestVal
        bestA = prev1

        prev1 = prev2 = bestB = 0
        for val in nums[1:]: #everything after 1
            highestVal = max(prev1, prev2 + val)
            prev2 = prev1
            prev1 = highestVal
        bestB = prev1
        return max(bestB, bestA)