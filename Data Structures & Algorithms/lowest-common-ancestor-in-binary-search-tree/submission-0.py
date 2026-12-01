# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        '''
        U: returning the lowest common ancestor of two nodes p and q
            I: root node
            O: node ancestor
            C: min two nodes in input
               p!=q
            E: two nodes
                when ancestor is p or q
        M: DFS
        '''

        # p and q different levels
        if root == p or root == q: 
            return root

        # if one is gt and one lt
        if (q.val < root.val and p.val > root.val) or (q.val > root.val and p.val < root.val):
            return root

        # if both on left:
        if (q.val < root.val and p.val < root.val):
            return self.lowestCommonAncestor(root.left, p, q)

        # if both on right:
        else:
            return self.lowestCommonAncestor(root.right, p, q)


