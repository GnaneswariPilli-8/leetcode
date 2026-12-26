# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        lst = []
        temp = head
        while temp:
            lst.append(temp.val)
            temp = temp.next
        return lst == lst[::-1]
        