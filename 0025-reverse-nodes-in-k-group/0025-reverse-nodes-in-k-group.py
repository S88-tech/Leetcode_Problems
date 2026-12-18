# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or k == 1:
            return head

        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # 1. Find the k-th node from group_prev
            kth = self._get_kth(group_prev, k)
            if not kth:
                break

            group_next = kth.next

            # 2. Reverse the current group of k nodes
            prev, curr = group_next, group_prev.next
            while curr != group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # 3. Reconnect the reversed group with the previous part
            tmp = group_prev.next  # Original head becomes the new tail
            group_prev.next = kth  # kth node becomes the new head
            group_prev = tmp       # Move group_prev to the end of this group

        return dummy.next

    def _get_kth(self, curr: ListNode, k: int) -> ListNode | None:
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr