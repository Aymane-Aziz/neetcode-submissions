class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool: 
        Valid = True
        for i in range(len(board)):
            seen = set()
            for num in board[i]:
                if num != ".":
                    if num in seen:
                        return False
                    seen.add(num)
        for i in range(len(board[0])):
            seen = set()
            for j in range(len(board)):
                num =  board[j][i]
                if num  != ".":
                    if num in seen:
                        return False
                    seen.add(num)
        for k in range(0, 9, 3):
            for i in range(0, 9, 3):
                seen = set()

                for j in range(k, k+3):
                    for c in range(i, i+3):
                        num = board[j][c]

                        if num != ".":
                            if num in seen:
                                return False
                            seen.add(num)

        return True
        
            



            




        