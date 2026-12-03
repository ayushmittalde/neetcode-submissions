from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if not root:
            return []

        sol = []
        temp = []
        q = deque([root, None])

        while True:
            x = q.popleft()

            if x is None:
                sol.append(temp)
                temp = []

                if len(q) == 0:
                    break

                q.append(None)
                continue

            temp.append(x.val)

            if x.left:
                q.append(x.left)

            if x.right:
                q.append(x.right)

        return sol