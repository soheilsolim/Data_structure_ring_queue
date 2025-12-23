class CircularQueue:
    def __init__(self, limit):
        self.limit = limit
        self.queue = [None] * limit
        self.front = self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.limit == self.front

    def enqueue(self, data):
        if self.is_full():
            print("Queue is full!")
            return
        if self.is_empty():
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.limit
        self.queue[self.rear] = data
        print(f"Enqueued: {data}")

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty!")
            return None
        removed_data = self.queue[self.front]
        if self.front == self.rear:  # Only one element was present
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.limit
        print(f"Dequeued: {removed_data}")
        return removed_data

    def peek(self):
        if self.is_empty():
            print("Queue is empty!")
            return None
        return self.queue[self.front]

    def display(self):
        if self.is_empty():
            print("Queue is empty!")
            return
        index = self.front
        while True:
            print(self.queue[index], end=' ')
            if index == self.rear:
                break
            index = (index + 1) % self.limit
        print()

# Example Usage
cq = CircularQueue(5)
if __name__ == "__main__":

    cq.enqueue(10)
    cq.enqueue(20)
    cq.enqueue(30)
    cq.enqueue(40)
    cq.enqueue(50)
    cq.display()  # Output: 10 20 30 40 50

    cq.dequeue()
    cq.display()  # Output: 20 30 40 50

    cq.enqueue(60)
    cq.display()  # Output: 20 30 40 50 60 (Queue is full after this)

    cq.enqueue(70) # Queue is full