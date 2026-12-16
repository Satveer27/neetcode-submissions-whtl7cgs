class Solution:
    def search(self, nums: List[int], target: int) -> int:
        mid = int(len(nums)/2)
        isBack = True

        if target > nums[mid]:
            isBack = False

        while mid < len(nums) and mid >= 0:
            if nums[mid] == target:
                return mid
            else:
                if isBack:
                    mid -= 1
                else:
                    mid += 1

        return -1