class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        myDict = {}

        for num in nums:
            if num not in myDict:
                myDict[num] = 1
            else:
                return num
        