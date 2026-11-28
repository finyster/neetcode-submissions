class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                num = board[r][c]
                boxid = c // 3 + (r // 3) * 3
                if num == ".":
                    continue
                if (num in rows[r] or num in cols[c] or num in boxes[boxid]):
                    return False
                
                rows[r].add(num)
                cols[c].add(num)
                boxes[boxid].add(num)
        return True
