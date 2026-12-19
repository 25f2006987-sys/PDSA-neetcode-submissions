# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        curr = dummy
        count = 0
        tail1 = None
        tail2 = None
        tmp = []
        while curr:
            if count == left - 1:
                tail1 = curr
            if count == right:
                tail2 = curr.next
            if count >= left and count <= right:
                tmp.append(curr)
            curr = curr.next
            count += 1
        
        curr = tail1
        while tmp:
            curr.next = tmp.pop()
            curr = curr.next
        curr.next = tail2
        return dummy.next