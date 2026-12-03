class Solution: #variables and not in a list, better space complexity
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        prev1 = max(nums[0], nums[1])  #9
        prev2 = nums[0] #2
        for i in range(2,len(nums)):
            currVal = max(prev2 + nums[i], prev1)#(10, 9), (12,10), (16, 10)
            prev2 = prev1 #9, 10, 10
            prev1 = currVal #10, 12 , 16
        return prev1

