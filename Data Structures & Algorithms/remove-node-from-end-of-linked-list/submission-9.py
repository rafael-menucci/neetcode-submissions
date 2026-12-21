# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        reversed_head = self.reverse_list(head)
        # self.print_list(reversed_head)
        prev = None
        curr = reversed_head
        i = 1
        while curr and i <= n:
            nxt = curr.next
            if i == n:
                if prev is None:
                    reversed_head = nxt
                    break
                prev.next = nxt
            prev = curr
            curr = nxt
            i += 1
        invert_reverse = self.reverse_list(reversed_head)
        # self.print_list(reversed_head)
        # self.print_list(invert_reverse)

        return invert_reverse

    def reverse_list(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def print_list(self, head: Optional[ListNode]) -> None:
        _list = []
        curr = head
        while curr:
            _list.append(curr.val)
            curr = curr.next
        print(_list)
        return