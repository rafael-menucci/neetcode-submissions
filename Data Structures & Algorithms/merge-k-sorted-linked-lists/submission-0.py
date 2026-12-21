# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        map_: defaultdict[int, list[ListNode]] = defaultdict(list)

        for list_ in lists:
            curr = list_
            while curr:
                key = curr.val
                map_[key].append(curr)
                curr = curr.next

        dummy = ListNode()

        ordered_keys = sorted(map_.keys())
        curr = dummy
        for key in ordered_keys:
            nodes = map_[key]
            for node in nodes:
                curr.next = node
                curr = curr.next

        return dummy.next