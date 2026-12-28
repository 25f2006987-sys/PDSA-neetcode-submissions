# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        import math
        curr=head
        while curr and curr.next is not None:
            tmp_g=math.gcd(curr.val, curr.next.val)
            tmp_n=ListNode(tmp_g,curr.next)
            curr.next=tmp_n
            curr=tmp_n.next
        return head