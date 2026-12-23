# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # Check if a tree is a valid binary search tree. What that means is the left child is always smaller than the root and the right child is always greater than the root. therefore we need to traverse each point of the tree and compare the root node to its children. This would most likely work best with a breadth first search approach. where we take the root node at each point compare the children to its parent and if valid we continue if false we return false. This would go to almost every node so it would be O(n) time and we need a queue structure so O(n) space. What about the case that a value is the same as the root? then we should return false 
        # what about for repeated values? Maybe we keep a hash map that can check if a value has been seen or not. that would still make the space O(n)
        # ok this is not a valid implementation we need to consider the bounds that it exists within because a descendant value much later on could be outside the range of possible values but checking the immediate parent will not help that so we need to consider an expanding range as we go. 
        if not root:
            return True

        q = deque([(root, float("-inf"), float("inf"))])

        while q:
            node, left, right = q.popleft()
            # if we move to the left side that means no matter what the value cannot be greater than the current node we are at so that defines the new right side but if we move to the right the left side can never be smaller than the root. because EVERYTHING on the right side will always be bigger than ANYTHING on the left side. and vice versa
            if not (left < node.val < right):
                return False
            # if it doesnt match this condition it is not valid. This problem is all about taking advantage of the BST property and applying the universal rule of everything right is always bigger than anything left on the global scale
            if node.left:
                q.append((node.left, left, node.val))
            if node.right:
                q.append((node.right, node.val, right))
            
        return True

        