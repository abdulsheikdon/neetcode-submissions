class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #validate columns
        for i in range(9):
            s = set()
            for j in range(9):
                item = board[i][j]
                if item in s:
                    return False
                elif item != '.':
                    s.add(item)
        #validate rows
        for i in range(9):
            s = set()
            for j in range (9):
                item = board[j][i]
                if item in s:
                    return False
                elif item != '.':
                    s.add(item)

        #validate 3x3 boxes
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                s = set()
                for row in range(i, i+3):
                    for col in range(j, j+3):
                        item = board[row][col]
                        if item in s:
                            return False
                        elif item != '.':
                            s.add(item)
                            
        return True