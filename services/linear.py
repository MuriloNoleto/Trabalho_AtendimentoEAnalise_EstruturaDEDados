class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current= self.head
        while current.next:
            current= current.next
        current.next = new_node
        
    def remove_by_id(self, client_id):
        current= self.head
        previous = None
        while current:
            if current.data.id ==client_id:
                if previous:
                    previous.next = current.next
                else:
                    self.head= current.next
                return True
            previous = current
            current = current.next
        return False

class Queue:
    def __init__(self):
        self.items= []
        
    def enqueue(self, item):
        self.items.append(item)
        
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None
        
    def is_empty(self):
        return len(self.items) == 0

class PriorityQueue:
    def __init__(self):
        self.items =[]
        
    def enqueue(self, item):
        self.items.append(item)
        
    def dequeue(self):
        if self.is_empty():
            return None
        highest_idx = 0
        for i in range(1, len(self.items)):
            if self.items[i].prioridade > self.items[highest_idx].prioridade:
                highest_idx = i
        return self.items.pop(highest_idx)
        
    def is_empty(self):
        return len(self.items) ==0

class Stack:
    def __init__(self):
        self.items = []
        
    def push(self, item):
        self.items.append(item)
        
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
        
    def is_empty(self):
        return len(self.items)==0