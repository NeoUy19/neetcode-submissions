class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        #A: skip the first
        prev2 = prev1 = bestA=0
        for val in nums[1:]:
                currVal = max(prev2 + val, prev1)
                prev2 = prev1
                prev1 = currVal
                bestA = prev1
        #B: Dont skip the first, exclude last house
        prev2 = prev1 = bestB=0
        for val in nums [:-1]:
                currVal = max(prev2 + val, prev1)
                prev2 = prev1
                prev1 = currVal
                bestB = prev1
        return max(bestB, bestA)