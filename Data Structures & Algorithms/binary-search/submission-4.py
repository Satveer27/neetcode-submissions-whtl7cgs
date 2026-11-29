class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) ==  1:
            if nums[0] == target:
                return 0
            else:
                return -1


        mid = int((len(nums)/2)) - 1
        forward = False

        if target > nums[mid]:
            forward = True
        

        while mid < len(nums) and mid >= 0:
            if nums[mid] == target:
                return mid
            elif target > nums[mid] and forward:
                mid += 1
            elif target < nums[mid] and not forward:
                mid -= 1
            else:
                return -1
        
        return -1
