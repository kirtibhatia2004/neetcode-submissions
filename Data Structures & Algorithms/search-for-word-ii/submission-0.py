class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board, words):

        root = TrieNode()

        # Build Trie
        for word in words:
            curr = root

            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()

                curr = curr.children[ch]

            curr.word = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(r, c, node):

            ch = board[r][c]

            if ch not in node.children:
                return

            curr = node.children[ch]

            # Found a complete word
            if curr.word:
                result.append(curr.word)
                curr.word = None

            # Mark visited
            board[r][c] = '#'

            # Explore 4 directions
            for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] != '#':
                        dfs(nr, nc, curr)

            # Backtrack
            board[r][c] = ch

        # Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result