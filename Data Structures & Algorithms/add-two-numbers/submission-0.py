# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # given 2 non-empty lists that are ordered from 1,2,3 ordering. So we need to take the lists convert it back into the full number that is reversed and then add the 2 numbers together. And the returned value needs to be a linked list in reverse order. of each digit. Wait I just noticed an interesting property. When added together sequentially it gives the proceeding value in the linked list. [1,2,3] + [4,5,6] results in [5,7,9] so what happens in a 9+9 scenario resulting in 18 do i just add the values together and then carry a number forward so 9 + 9 on is simply carrying that value forward to the next node to be added so if 1,2,3,9 + 4,5,6,9 then it would equal 5,7,9,8,1
        newNode = ListNode()
        head = newNode
        carry = 0

        while l1 or l2 or carry:
            a = l1.val if l1 else 0
            b = l2.val if l2 else 0

            total = a+b+carry

            carry = total//10

            head.next = ListNode(total%10)
            head = head.next

            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return newNode.next


