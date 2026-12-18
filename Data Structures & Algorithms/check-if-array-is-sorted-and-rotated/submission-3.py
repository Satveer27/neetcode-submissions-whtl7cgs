class Solution:
    def check(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return True

        drop = 0
        
        for i in range(len(nums)):
            next_idx = (i + 1) % len(nums)

            if nums[next_idx] < nums[i]:
                drop += 1
        
        if drop > 1:
            return False

        return True