# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

from collections import deque

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:

        parent = {}

        def find_parent(node,par):

            if not node:
                return

            parent[node] = par

            find_parent(node.left,node)
            find_parent(node.right,node)

        find_parent(root,None)

        queue = deque([target])
        visited=set()

        visited.add(target)
        distance=0

        while queue:
            if distance == k:
                break

            size = len(queue) 

            for i in range(size):
                node = queue.popleft()

                for neighbor in (node.left, node.right, parent[node]):

                    if neighbor and neighbor not in visited:

                        visited.add(neighbor)
                        queue.append(neighbor)

            distance += 1

        return [node.val for node in queue]
        