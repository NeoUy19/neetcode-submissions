class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        mapped = [0] * (max(nums) + 1) #Create mapped, have the size be = the largest number in nums and set each value to 0
        for num in nums:
            mapped[num] += num
        prev1 = prev2 = 0
        for val in mapped:
            largestVal = max(prev1, prev2 + val)
            prev2 = prev1
            prev1 = largestVal
        return prev1
