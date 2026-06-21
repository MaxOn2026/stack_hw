from stack import Stack


def is_balanced_brackets(brackets: str) -> str:
    """
    Проверяет сбалансированность скобок в строке.
    
    Args:
        brackets: строка, содержащая скобки ()[]{}
        
    Returns:
        'Сбалансированно' или 'Несбалансированно'
    """
    matching = {')': '(', ']': '[', '}': '{'}
    opening = {'(', '[', '{'}
    stack = Stack()
    
    for char in brackets:
        if char in opening:
            stack.push(char)
        elif char in matching:
            if stack.is_empty or stack.peek() != matching[char]:
                return "Несбалансированно"
            stack.pop()
    
    if stack.is_empty:
        return "Сбалансированно"
    else:
        return "Несбалансированно"