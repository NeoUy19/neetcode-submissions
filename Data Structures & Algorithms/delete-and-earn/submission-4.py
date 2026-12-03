class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        mapped = [0] * (max(nums )+1)
        for num in nums:
            mapped[num] += num
        prev1 = prev2 = 0
        for val in mapped:
            currVal = max(prev2 + val, prev1)
            prev2 = prev1
            prev1 = currVal
        return prev1