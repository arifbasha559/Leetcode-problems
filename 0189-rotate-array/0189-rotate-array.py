class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(k):
            i = len(nums) - 1
            n = 0
            while i > n:
                nums[i], nums[i - 1] = nums[i - 1], nums[i]
                i -= 1
