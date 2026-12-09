# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Maximum depth of a binary tree is its depth. that is counted by the longest path it takes from start to finish. Evidentaly this is gonna be a depth first search problem where i can use at each step of the graph from bottom up we choose whatever has had the largest depth so far. and keep on going until the top. 
        if not root:
            return 0 
        
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))