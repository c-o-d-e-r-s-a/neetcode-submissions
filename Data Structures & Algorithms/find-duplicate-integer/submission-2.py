class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        #Solution where we don't need any extra space but will need to modify the original list

        #We first look at the number and then change the index of that number in our list to a negative, if it is already negative that means we have visited that number before so we just return the number

        for i in range(0, len(nums)):
            idx = abs(nums[i]) - 1
            if nums[idx] > 0:
                nums[idx] *= -1
            else:
                return abs(nums[i])