# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2

        res = list1
        previous = None

        while list1 != None and list2 != None:
            if list1.val >= list2.val:
                if previous:
                    temp2 = list2.next
                    previous.next = list2
                    list2.next = list1
                    previous = list2
                    list2 = temp2
                    continue

                temp = list2.next
                list2.next = list1
                list1 = list2
                res = list1
                list2 = temp
                continue
            
            previous = list1
            list1 = list1.next

        if list2 != None:
            previous.next = list2


        return res
            
            