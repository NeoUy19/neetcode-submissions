class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ret = [0] * len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures): #(index, temperature)
            while stack and temperatures[stack[-1]] < temp:
                topInd = stack.pop()
                ret[topInd] = i - topInd
            stack.append(i)
        return ret
