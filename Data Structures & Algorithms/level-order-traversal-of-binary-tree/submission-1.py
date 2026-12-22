# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # so we need to return each level as a nested list. So that means we need to know at what point we have reached a new level. This needs to be a binary search. We know that the way a binary search works is to go to every node at a certain level first before moving on to the next level. We can use a queue to do this. But how are we defining to get the next level? What property are we taking advantage of?  

        if not root:
            return []

        q = deque()
        next_q = deque()

        q.append(root)

        level_order_traverse_list = []

        tempList = []

        while q:
            node = q.popleft()

            tempList.append(node.val)

            if node.left:
                next_q.append(node.left)
            if node.right:
                next_q.append(node.right)
            # if i dont create an extra queue to hold the values it doesnt work because of the q check. Therefore I need another queue that holds the next rows children. Each iteration builds that current levels values so we only update once we have been to every value in the level and once that has happened the next queue holds all the values for the next level. So at that point we know it needs to reset for the next level. This runs in O(n) time and O(2n) space for the 2 queues which translates to O(n) space.
            if not q:
                level_order_traverse_list.append(tempList)
                tempList = []
                q = next_q
                next_q = deque()
            
        return level_order_traverse_list

            
        # if we create a new list each time the q is empty then we can create each set.
        