from typing import Iterable


class Stack:
    def __init__(self):
        self.stack = []

    @property    
    def is_empty(self):
        return len(self.stack) == 0
    
    def push(self, item):
        self.stack.append(item)
        
    def pop(self):
        if self.is_empty:
            raise IndexError("Stack is empty")
        return self.stack.pop()
        
    def peek(self):
        return self.stack[-1]
    
    @property
    def size(self):
        return len(self.stack)
    
    
def is_balanced_brackets(brackets: str) -> str:
    matching = {
        ')': '(',
        ']': '[',
        '}': '{'
        }
    
    opening = {'(', '[', '{'}
    stack = Stack()
    
    for char in brackets:
        if char in opening:
            stack.push(char)
        elif char in matching:
            if stack.is_empty or stack.peek() != matching[char]:
                return 'Несбалансированно'
            stack.pop()
            
    if stack.is_empty:
        return 'Сбалансированно'
    else:
        return 'Несбалансированно'
    
    
