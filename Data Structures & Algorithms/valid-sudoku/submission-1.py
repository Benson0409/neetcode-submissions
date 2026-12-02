class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        box = set()

        row = len(board)
        col = len(board[0])


        for i in range(row):
            for j in range(col):
                if board[i][j] ==".":
                    continue
                if board[i][j] in box:
                    return False
                box.add(board[i][j])

            box = set()

        for i in range(col):
            for j in range(row):
                if board[j][i] ==".":
                    continue
                if board[j][i] in box:
                    return False
                box.add(board[j][i])
            box = set()

        for i in range(0,row,3):
            for j in range(0,col,3):
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        if board[r][c] == ".":
                            continue
                        if board[r][c] in box:
                            return False
                        box.add(board[r][c])
            
                box = set()

        return True
        
        