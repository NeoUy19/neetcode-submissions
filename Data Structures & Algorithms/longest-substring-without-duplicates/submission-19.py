class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longestLen = 0
        leftPtr = 0
        rightPtr = 0
        seen = set()
        while rightPtr < len(s):
            while s[rightPtr] in seen:
                seen.remove(s[leftPtr])
                leftPtr += 1
            seen.add(s[rightPtr])
            longestLen = max(longestLen, rightPtr - leftPtr + 1)
            rightPtr += 1
        return longestLen


            