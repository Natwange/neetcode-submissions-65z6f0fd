# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        '''
        U: return true if the linked list has a cycle, otherwise false
            I: Linked
            O: boolean
            C: 
            E: one node -> 
               
        M: Slow-fast pointer (Floyd Cycle)
           
        slow, fast = head, head

        while slow and fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False'''

        hash_set = set()
        curr = head

        while curr:
            if curr in hash_set:
                return True
            hash_set.add(curr)
            curr = curr.next

        return False

