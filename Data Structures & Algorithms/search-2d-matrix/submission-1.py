class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m = 0
        n = 0
        # check if target out of bounds
        if target > matrix[-1][-1] or target < matrix[0][0]:
            return False

        # find which row it's in
        while m < len(matrix) and matrix[m][-1] < target:
            #print(matrix[m][n])
            m += 1


        nl = 0
        left = matrix[m][nl]
        nr = len(matrix[0]) -1
        right = matrix[m][nr]

        # from here, the normal binary search 
        # but left = nl and right = nr
        
        while nl <= nr:
            nm = (nl + nr) // 2
            mid = matrix[m][nm]
            if target > mid:
                nl = nm + 1
                left = matrix[m][nl]
            elif target < mid:
                nr = nm - 1
                right = matrix[m][nr]
            else:
                return True
        return False




