# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        nums_1: deque[int] = deque()
        nums_2: deque[int] = deque()

        curr_1 = l1
        while curr_1:
            nums_1.appendleft(curr_1.val)
            curr_1 = curr_1.next

        curr_2 = l2
        while curr_2:
            nums_2.appendleft(curr_2.val)
            curr_2 = curr_2.next

        num_1 = "".join([str(a) for a in nums_1])
        num_2 = "".join([str(a) for a in nums_2])

        sum_ = int(num_1) + int(num_2)

        dummy = ListNode(0)
        prev = dummy
        for d in reversed(str(sum_)):
            node = ListNode(val=int(d))
            prev.next = node
            prev = prev.next

        return dummy.next