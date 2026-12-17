# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.best = 0

        def depth(node):
            if node is None:
                return 0

            count_left = depth(node.left)
            count_right = depth(node.right)
            rute = count_left + count_right
            if rute > self.best:
                self.best = rute

            return 1 + max(count_left, count_right)

        depth(root)
        return self.best
        

            
        