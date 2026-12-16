class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        mid = int(len(matrix)/2)
        isBackOuter = True
    
        if target > matrix[mid][-1]:
            isBackOuter = False

        while mid >= 0 and mid < len(matrix):
            start = matrix[mid][0]
            end = matrix[mid][-1]

            if target == end or target == start:
                return True
            
            if target < end and target > start:
                inner_mid = int(len(matrix[mid])/2)
                isBack = True

                if target > matrix[mid][inner_mid]:
                    isBack = False
                
                while inner_mid >= 0 and inner_mid < len(matrix[mid]):
                    if target ==matrix[mid][inner_mid]:
                        return True
                    if isBack:
                        inner_mid -= 1
                    else:
                        inner_mid += 1
                
                return False


            elif target > end and not isBackOuter:
                mid += 1
            elif target < start and isBackOuter:
                mid -= 1
            else:
                return False
            
        return False