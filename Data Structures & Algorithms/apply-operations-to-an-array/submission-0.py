class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        n = len(nums)

    # Step 1: Merge adjacent equal elements in-place
        for i in range(n - 1):
          if nums[i] == nums[i + 1]:
            nums[i] *= 2
            nums[i + 1] = 0

    
        slow = 0
        for fast in range(n):
           if nums[fast] != 0:
               nums[slow], nums[fast] = nums[fast], nums[slow]
               slow += 1

        return nums
        
