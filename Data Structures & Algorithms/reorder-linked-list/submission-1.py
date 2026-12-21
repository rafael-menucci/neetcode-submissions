# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        if head is None:
            return None

        if head.next is None:
            return None
            
        # 1. Find half
        slow, fast = head.next, head.next.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Split into 2 linked lists
        first_part = head
        second_part = slow.next
        slow.next = None

        # 3. Invert second part
        prev = None
        curr = second_part
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        self.print_list(prev)
        
        reversed_second_par = prev

        # # 4. Merge lists

        curr_1 = first_part
        curr_2 = reversed_second_par

        while curr_1 and curr_2:
            curr_1_next = curr_1.next
            curr_2_next = curr_2.next
            curr_1.next = curr_2
            curr_2.next = curr_1_next
            curr_1 = curr_1_next
            curr_2 = curr_2_next
        
        return

    def print_list(self, head: Optional[ListNode]):
        list_ = []
        while head:
            list_.append(head.val)
            head = head.next
        print(list_)
        return
                