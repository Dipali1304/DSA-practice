# Given the head of a linked list, remove the nth node from the end and return the updated list.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def removeNthFromEnd(head, n):
    dummy = ListNode(0)
    dummy.next = head

    slow = dummy
    fast = dummy

    # Move fast pointer n+1 steps
    for i in range(n + 1):
        fast = fast.next

    # Move both pointers
    while fast:
        slow = slow.next
        fast = fast.next

    # Remove the required node
    slow.next = slow.next.next

    return dummy.next


# Create linked list
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

result = removeNthFromEnd(head, 2)

while result:
    print(result.val, end=" -> ")
    result = result.next

print("None")
