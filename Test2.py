# Removing a Node from a Singly Linked List
# ====================================
# Task: Implement a method      remove(data) in the      LinkedList class that removes the first occurrence of a node with the specified data from the list.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def remove(self, data):
        # If the list is empty, there is nothing to remove
        if self.head is None:
            print("List is empty, nothing to remove.")
            return

        # Case 1: The node to remove is the head
        if self.head.data == data:
            self.head = self.head.next
            return

        # Case 2: Search the rest of the list for the node
        current = self.head
        while current.next is not None:
            if current.next.data == data:
                # Bypass the node by pointing to the one after it
                current.next = current.next.next
                return
            current = current.next

        # If we get here, the value was not found in the list
        print(f"Value {data} not found in the list.")

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# --- Test Cases ---

my_list = LinkedList()
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print("Original list:")
my_list.print_list()


# Remove a middle node
my_list.remove(20)
print("After removing 20:")
my_list.print_list()


# Remove the head node
my_list.remove(10)
print("After removing 10 (head):")
my_list.print_list()


# Remove the tail node
my_list.remove(40)
print("After removing 40 (tail):")
my_list.print_list()


# Try to remove a value that doesn't exist
my_list.remove(99)
