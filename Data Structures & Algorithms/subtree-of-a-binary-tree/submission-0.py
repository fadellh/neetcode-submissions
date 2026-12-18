# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def isSameTree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if p == None and q == None:
                return True

            if p == None or q == None:
                return False

            if p.val != q.val:
                return False

            left_same = isSameTree(p.left, q.left)
            left_right = isSameTree(p.right, q.right)


            return left_same and left_right

        if subRoot is None:
            return True
        if root is None:
            return False
        if isSameTree(root, subRoot):
            return True

        left_has = self.isSubtree(root.left, subRoot)
        right_has = self.isSubtree(root.right, subRoot)

        return left_has or right_has         
