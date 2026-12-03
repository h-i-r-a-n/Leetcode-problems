# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        
        inorder_map ={}

        for i in range(len(inorder)):
            inorder_map[inorder[i]]=i

        pre_idx = 0

        def build(left, right):

            nonlocal pre_idx

            if left>right:
                return None

            root_val = preorder[pre_idx]

            pre_idx +=1

            root = TreeNode(root_val)

            inorder_idx = inorder_map[root_val]
            root.left = build(left, inorder_idx-1)
            root.right = build(inorder_idx+1,right)

            return root

        return build(0, len(inorder)-1)