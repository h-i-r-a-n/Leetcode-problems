# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        
        if not root:
            return 0

        lh = self.findHeightLeft(root)
        rh = self.findHeightRight(root)

        if lh == rh:
            return (1 << lh) - 1

        return 1 + self.countNodes(root.left) + self.countNodes(root.right)


    def findHeightLeft(self, root):

        height = 0

        while root:
            height += 1
            root = root.left

        return height


    def findHeightRight(self, root):

        height = 0

        while root:
            height += 1
            root = root.right

        return height