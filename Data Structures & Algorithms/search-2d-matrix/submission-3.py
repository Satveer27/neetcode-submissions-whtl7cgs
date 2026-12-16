class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo = 0
        hi = len(matrix) - 1

        while lo<=hi:
            mid = int(lo + ((hi-lo)/2))
            start = matrix[mid][0]
            end = matrix[mid][-1]

            if target == end or target == start:
                return True
            
            if target < end and target > start:
                inner_lo = 0
                inner_hi = len(matrix[mid]) - 1
                
                while inner_lo <= inner_hi:
                    inner_mid = int(inner_lo + ((inner_hi-inner_lo)/2))

                    if target == matrix[mid][inner_mid]:
                        return True
                    if target > matrix[mid][inner_mid]:
                        inner_lo = inner_mid + 1
                    else:
                        inner_hi = inner_mid - 1
                
                return False


            elif target > end:
                lo = mid + 1

            else:
                hi = mid - 1
            
            
        return False