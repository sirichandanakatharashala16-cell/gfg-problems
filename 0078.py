# Implement Stack using Array

class myStack:
    def __init__(self, n):
        # Define Data Structures
        self.n = n
        self.stack = [0] * n
        self.top = -1

    
    def isEmpty(self):
        # Check if stack is empty
        return self.top == -1

    
    def isFull(self):
        # Check if stack is full
        return self.top == self.n-1

    
    def push(self, x):
        # Insert x at the top of the stack
        if self.isFull():
            return
        self.top += 1
        self.stack[self.top] = x

    def pop(self):
        # Removes an element from the top of the stack
        if self.isEmpty():
            return -1
        x = self.stack[self.top]
        self.top -= 1
        return x

    
    def peek(self):
        # Returns the top element of the stack
        if self.isEmpty():
            return -1
        return self.stack[self.top]
