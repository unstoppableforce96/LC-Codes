class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                box = (r // 3) * 3 + (c // 3)

                if val == ".":
                    empty.append((r, c, box))
                else:
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[box].add(val)

        def dfs(idx):
            if idx == len(empty):
                return True

            r, c, box = empty[idx]

            for val in "123456789":
                if val in rows[r] or val in cols[c] or val in boxes[box]:
                    continue

                board[r][c] = val
                rows[r].add(val)
                cols[c].add(val)
                boxes[box].add(val)

                if dfs(idx + 1):
                    return True

                board[r][c] = "."
                rows[r].remove(val)
                cols[c].remove(val)
                boxes[box].remove(val)

            return False

        dfs(0)