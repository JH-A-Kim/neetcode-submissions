# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # array of k linked lists lists where each list is sorted in ascending order. Return the merged sorted linked list. So what properties do i need to keep in mind? At each step of every linked list I need to get the smallest value append it and then only iterate that linked list forward. How do i get each value to iterate forward and only strictly those values? So i can use a merge algorithm to merge 2 lists at each step and add that merged list into the list and once there is only one linked list inside the array that means its the sorted version. I need a helper function to implement this but otherwise should be chill.
        if not lists or len(lists) == 0:
            return None

        while len(lists)>1:
            mergedLists = []

            for i in range(0, len(lists), 2):
                # this is to get both heads.
                l1 = lists[i]
                l2 = lists[i+1] if (i+1)<len(lists) else None

                mergedLists.append(self.mergeLists(l1, l2))
            lists = mergedLists
        return lists[0]
    
    def mergeLists(self, l1, l2):
        dummy = ListNode()
        tail = dummy

        while l1 and l2:
            if l1.val<l2.val:
                tail.next = l1
                l1=l1.next
            else:
                tail.next = l2
                l2=l2.next
            tail = tail.next
        
        if l1:
            tail.next = l1
        if l2:
            tail.next = l2
        
        return dummy.next

        # this literally is merge sort but with linked lists 



        