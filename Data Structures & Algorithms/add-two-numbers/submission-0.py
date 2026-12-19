# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1,curr2,c1,c2=l1,l2,[],[]
        while curr1 is not None:
            c1.append(curr1.val)
            curr1=curr1.next
        while curr2 is not None:
            c2.append(curr2.val)
            curr2=curr2.next
        n1,n2,num1,num2=len(c1),len(c2),0,0
        for i in range(n1):
            num1+=c1[i]*10**i
            
        for i in range(n2):
            num2+=c2[i]*10**i
            
        num=str(num1+num2)
        n=len(num)
        head=ListNode(int(num[-1]))
        curr=head
        for i in range(n-2,-1,-1):
            curr.next=ListNode(int(num[i]))
            curr=curr.next

        return head
