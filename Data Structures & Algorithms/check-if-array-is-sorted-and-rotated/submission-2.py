class Solution:
    def check(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return True

        smallest_idx = None
    
        # Find smallest
        for i in range(len(nums)):
            if smallest_idx is None:
                smallest_idx = i
            elif nums[smallest_idx] > nums[i]:
                smallest_idx = i
        
        for _ in range(len(nums)-1):
            next_idx = (smallest_idx + 1) % len(nums)
            curr_idx = smallest_idx % len(nums)

            if nums[next_idx] < nums[curr_idx]:
                return False
            
            smallest_idx += 1
        
        return True