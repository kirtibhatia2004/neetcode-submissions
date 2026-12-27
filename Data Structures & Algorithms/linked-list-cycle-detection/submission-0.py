# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        j = head
        while j and j.next:
            slow = slow.next
            j = j.next.next
            if j == slow:
                return True
        return False

