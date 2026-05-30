

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None


    def build(self, values):
        for val in reversed(values):
            node = Node(val)
            node.next = self.head
            self.head = node


    def reverse_recursive(self, node):

        if node is None or node.next is None:
            return node


        new_head = self.reverse_recursive(node.next)


        node.next.next = node
        node.next = None

        return new_head

    def reverse(self):
        self.head = self.reverse_recursive(self.head)


    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) if elements else "Empty list")




ll = LinkedList()
ll.build([10, 20, 30, 40, 50])

print("Original list: ", end="")
ll.display()

ll.reverse()

print("Reversed list: ", end="")
ll.display()