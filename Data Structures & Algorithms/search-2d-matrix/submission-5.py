class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m = 0
        n = 0
        # check if target out of bounds
        if target > matrix[-1][-1] or target < matrix[0][0]:
            return False

        # find which row it's in
        ml = 0
        mr = len(matrix) -1
        while ml <= mr:
            mm = (ml + mr) // 2
            mid = matrix[mm][0]
            if target > matrix[mm][0]:
                ml = mm + 1
            elif target < matrix[mm][0]:
                mr = mm - 1
            else:
                return True
        m = mr


        nl = 0
        nr = len(matrix[0]) -1

        # find which index in array
        while nl <= nr:
            nm = (nl + nr) // 2
            mid = matrix[m][nm]
            if target > mid:
                nl = nm + 1
            elif target < mid:
                nr = nm - 1
            else:
                return True
        return False

        print(m)




