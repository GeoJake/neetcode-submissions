# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1, curr2 = l1, l2
        carry = 0
        total = []

        dummy = ListNode()
        head = dummy

        while curr1 or curr2:
            val = 0
            if curr1:
                val += curr1.val
                curr1 = curr1.next
            if curr2:
                val += curr2.val
                curr2 = curr2.next
            
            val += carry
            if val > 9:
                carry = 1
                val -= 9
            else:
                carry = 0
                
            head.next = ListNode(val - carry)
            head = head.next

        if carry:
            head.next = ListNode(carry)

        return dummy.next