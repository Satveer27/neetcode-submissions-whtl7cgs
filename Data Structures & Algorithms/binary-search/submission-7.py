class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        hi = len(nums) - 1

        while lo <= hi:
            mid = int(lo + (hi - lo) / 2)
            if target == nums[lo]:
                return lo
            
            if target == nums[hi]:
                return hi

            if target == nums[mid]:
                return mid
            
            if target > nums[mid]:
                lo = mid + 1
            else:
                hi = mid - 1
        
        return -1
