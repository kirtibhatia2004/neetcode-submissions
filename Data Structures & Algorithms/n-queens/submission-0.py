class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        board = [["."] * n for _ in range(n)]
        ans = []

        def backtrack(row):

            if row == n:
                ans.append(["".join(r) for r in board])
                return

            for col in range(n):

                # Check column
                safe = True

                for r in range(row):
                    if board[r][col] == "Q":
                        safe = False

                # Check upper-left diagonal
                r, c = row - 1, col - 1

                while r >= 0 and c >= 0:
                    if board[r][c] == "Q":
                        safe = False
                    r -= 1
                    c -= 1

                # Check upper-right diagonal
                r, c = row - 1, col + 1

                while r >= 0 and c < n:
                    if board[r][c] == "Q":
                        safe = False
                    r -= 1
                    c += 1

                if safe:
                    board[row][col] = "Q"

                    backtrack(row + 1)

                    # Backtrack
                    board[row][col] = "."

        backtrack(0)

        return ans