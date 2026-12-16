class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            nxt = curr.next   # save the rest of the list
            curr.next = prev  # reverse the pointer
            prev = curr       # advance prev
            curr = nxt        # advance curr

        return prev