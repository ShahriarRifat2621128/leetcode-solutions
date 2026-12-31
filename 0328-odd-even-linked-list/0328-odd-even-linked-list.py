class Solution:
    def oddEvenList(self, head):
        if not head: return head
        odd,even,eh=head,head.next,head.next
        while even and even.next:
            odd.next=even.next; odd=odd.next
            even.next=odd.next; even=even.next
        odd.next=eh
        return head