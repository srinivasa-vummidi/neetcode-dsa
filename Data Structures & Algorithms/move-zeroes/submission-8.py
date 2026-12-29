class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        p = 0

        for i in range(0,len(nums)):
            if nums[i] != 0:
                temp = nums[p];
                nums[p] = nums[i]
                nums[i] = temp
                p += 1
        