class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def createLinkedList(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    cur = head
    for v in arr[1:]:
        cur.next = ListNode(v)
        cur = cur.next
    return head

head = createLinkedList([1, 2, 3, 4, 5])

newNode = ListNode(0)
newNode.next = head
head = newNode


class DoublyListNode:
    def __init__(self, x):
        self.val = x
        self.next = None
        self.prev = None


def createDoublyLinkedList(arr: 'List[int]') -> 'Optional[DoublyListNode]':
    if not arr:
        return None
    head = DoublyListNode(arr[0])
    current = head
    for val in arr[1:]:
        new_node = DoublyListNode(val)
        current.next = new_node
        new_node.prev = current
        current = current.next
    return head


