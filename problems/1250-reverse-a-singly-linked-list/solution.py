class Node:
    def __init__(self, value):
        self.val = value
        self.next = None


def reverse_linked_list(values, method):

    # Step 1: Build linked list
    head = None
    tail = None

    for value in values:
        node = Node(value)

        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node

    # Step 2: Reverse linked list

    if method == "iterative":

        prev = None
        curr = head

        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        head = prev

    elif method == "recursive":

        def reverse(head):

            if head is None or head.next is None:
                return head

            new_head = reverse(head.next)

            head.next.next = head
            head.next = None

            return new_head

        head = reverse(head)

    else:
        raise ValueError("Invalid method")

    # Step 3: Convert linked list back to Python list
    result = []

    curr = head

    while curr is not None:
        result.append(curr.val)
        curr = curr.next

    return result
