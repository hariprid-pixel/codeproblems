# 1. Reverse linked list (iterative & recursive)
def reverse_iterative(self):
    prev, cur = None, self.head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    self.head = prev

def reverse_recursive(self, node):
    if not node or not node.next:
        self.head = node
        return node
    rest = self.reverse_recursive(node.next)
    node.next.next = node
    node.next = None
    return rest

# 2. Detect cycle in linked list (Floyd’s algorithm)
def has_cycle(self):
    slow = fast = self.head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# 3. Evaluate postfix expression using stack
def eval_postfix(expr):
    stack = []
    for token in expr.split():
        if token.isdigit():
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()
            if token == '+': stack.append(a+b)
            elif token == '-': stack.append(a-b)
            elif token == '*': stack.append(a*b)
            elif token == '/': stack.append(a/b)
    return stack.pop()

print(eval_postfix("5 3 + 2 *"))  # (5+3)*2 = 16

# 4. Circular queue
class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.q = [None]*size
        self.front = self.rear = -1
    def enqueue(self, data):
        if (self.rear+1) % self.size == self.front:
            print("Queue Full")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear+1) % self.size
        self.q[self.rear] = data
    def dequeue(self):
        if self.front == -1:
            print("Queue Empty")
            return
        val = self.q[self.front]
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front+1) % self.size
        return val

# 5. Queue using two stacks
class QueueTwoStacks:
    def __init__(self):
        self.s1, self.s2 = [], []
    def enqueue(self, x):
        self.s1.append(x)
    def dequeue(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        if self.s2:
            return self.s2.pop()
        return None
