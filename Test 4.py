# Use Python's      collections.deque to implement a more efficient queue.
# Instructions:
# Implement a class      DequeQueue with the following methods:
# enqueue(item): Adds an item to the end of the queue.
# dequeue(): Removes and returns the item at the front of the queue. If the queue is empty, it should raise an exception.
# is_empty(): Returns True if the queue is empty, False otherwise.
# size(): Returns the number of items in the queue.
# Write a few test cases to demonstrate the functionality of the queue.

from collections import deque


class DequeQueue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise Exception("Queue is empty — nothing to dequeue.")
        return self.items.popleft()

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


# --- Test Cases ---

queue = DequeQueue()

# Test 1: Check empty queue
print("Test 1 — Is the queue empty?", queue.is_empty())


# Test 2: Enqueue items and check size
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print("\nTest 2 — Enqueued 10, 20, 30")
print("Is the queue empty?", queue.is_empty())
print("Queue size:", queue.size())


# Test 3: Dequeue and confirm FIFO order
print("\nTest 3 — Dequeue items (should follow FIFO order)")
print("Dequeued:", queue.dequeue())
print("Dequeued:", queue.dequeue())
print("Queue size after 2 dequeues:", queue.size())

# Test 4: Dequeue the last item
print("\nTest 4 — Dequeue last item")
print("Dequeued:", queue.dequeue())
print("Is the queue empty?", queue.is_empty())

# Test 5: Dequeue from empty queue (should raise exception)
print("\nTest 5 — Attempt to dequeue from empty queue")
try:
    queue.dequeue()
except Exception as e:
    print("Exception caught:", e)
