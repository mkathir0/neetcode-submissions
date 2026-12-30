# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        arr=[]
        curr=head
        while curr is not None:
            arr.append(curr.val)
            curr=curr.next

        arr.pop(len(arr)-n)

        dummy=ListNode()
        tail=dummy

        for i in range(len(arr)):
            tail.next=ListNode(arr[i])
            tail=tail.next
        
        return dummy.next
