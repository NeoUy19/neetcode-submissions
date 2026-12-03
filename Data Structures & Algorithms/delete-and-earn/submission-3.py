class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        mapped = [0] * (max(nums)+1)
        for num in nums:
            mapped[num] += num
        print(mapped)
        for i in range(2,len(mapped)):
            mapped[i] = (max(mapped[i-1], mapped[i-2] + mapped[i]))
        return mapped[-1]
