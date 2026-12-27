class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0
        while i < len(nums):
            if val == nums[i]:
                nums.remove(val)
            else:
                i += 1
    
            