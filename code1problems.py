
## MEDIUM PROBLEMS
# 1. Calculate power of a number (using operator and loop)
base = int(input("Enter base: "))
exp = int(input("Enter exponent: "))
print("Using **:", base ** exp)
result = 1
for _ in range(exp):
    result *= base
print("Using loop:", result)

# 2. Largest among three numbers
a, b, c = map(int, input("Enter three numbers: ").split())
print("Largest:", max(a, b, c))

# 3. Palindrome number
n = int(input("Enter number: "))
if str(n) == str(n)[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# 4. Perfect number (sum of divisors == number)
n = int(input("Enter number: "))
s = sum(i for i in range(1, n) if n % i == 0)
print("Perfect Number" if s == n else "Not Perfect")

# 5. Valid triangle (sum of angles = 180)
a, b, c = map(int, input("Enter 3 angles: ").split())
print("Valid" if a+b+c == 180 else "Invalid")

# 6. Roots of quadratic equation
import math
a, b, c = map(float, input("Enter a, b, c: ").split())
d = b*b - 4*a*c
if d > 0:
    r1 = (-b + math.sqrt(d)) / (2*a)
    r2 = (-b - math.sqrt(d)) / (2*a)
    print("Real & distinct:", r1, r2)
elif d == 0:
    r = -b / (2*a)
    print("Real & equal:", r)
else:
    print("Complex roots")

# 7. Triangle type
a, b, c = map(int, input("Enter 3 sides: ").split())
if a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")

# 8. Factorial
n = int(input("Enter number: "))
fact = 1
for i in range(1, n+1):
    fact *= i
print("Factorial:", fact)

# 9. Prime check
n = int(input("Enter number: "))
is_prime = all(n % i != 0 for i in range(2, int(n**0.5)+1)) and n > 1
print("Prime" if is_prime else "Not Prime")

# 10. Print all primes up to n
n = int(input("Enter n: "))
for i in range(2, n+1):
    if all(i % j != 0 for j in range(2, int(i**0.5)+1)):
        print(i, end=" ")

# 11. Fibonacci series
n = int(input("Enter n terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a+b

# 12. Sum of digits
n = int(input("Enter number: "))
print("Sum of digits:", sum(int(d) for d in str(n)))

# 13. Reverse a number
n = int(input("Enter number: "))
print("Reverse:", int(str(n)[::-1]))

# 14. Armstrong number
n = int(input("Enter number: "))
s = sum(int(d)**len(str(n)) for d in str(n))
print("Armstrong" if s == n else "Not Armstrong")

# 15. GCD / LCM
import math
a, b = map(int, input("Enter two numbers: ").split())
print("GCD:", math.gcd(a, b))
print("LCM:", abs(a*b)//math.gcd(a, b))

# 16. Character count in string
s = input("Enter string: ")
print("Count:", len(s))

# 17. Linked list: Create singly linked list & display
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def append(self, data):
        new = Node(data)
        if not self.head:
            self.head = new
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new
    def display(self):
        cur = self.head
        while cur:
            print(cur.data, end=" -> ")
            cur = cur.next
        print("None")

ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.display()

# 18. Insert node (beginning, end, pos)
def insert_begin(self, data):
        new = Node(data)
        new.next = self.head
        self.head = new
def insert_end(self, data):
        self.append(data)
def insert_pos(self, pos, data):
        new = Node(data)
        cur = self.head
        for _ in range(pos-1):
            cur = cur.next
        new.next = cur.next
        cur.next = new

# 19. Delete node by value
def delete(self, key):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            return
        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur:
            prev.next = cur.next

# 20. Count nodes
def count(self):
        cnt = 0
        cur = self.head
        while cur:
            cnt += 1
            cur = cur.next
        return cnt

# 21. Search element
def search(self, key):
        cur = self.head
        while cur:
            if cur.data == key:
                return True
            cur = cur.next
        return False

# 22. Stack using array
stack = []
stack.append(10)
stack.append(20)
print(stack.pop())

# Queue using array
from collections import deque
q = deque()
q.append(10)
q.append(20)
print(q.popleft())

# 23. Stack/Queue using linked list
class Stack:
    def __init__(self):
        self.top = None
    def push(self, data):
        node = Node(data)
        node.next = self.top
        self.top = node
    def pop(self):
        if not self.top: return None
        val = self.top.data
        self.top = self.top.next
        return val

class Queue:
    def __init__(self):
        self.front = self.rear = None
    def enqueue(self, data):
        node = Node(data)
        if not self.rear:
            self.front = self.rear = node
            return
        self.rear.next = node
        self.rear = node
    def dequeue(self):
        if not self.front: return None
        val = self.front.data
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return val

## HARD PROBLEMS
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

#---------SET1-------------#
# QUESTION 1
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def fibonacci_primes(n):
    fib = [0, 1]
    while fib[-1] + fib[-2] <= n:
        fib.append(fib[-1] + fib[-2])
    primes = [f for f in fib if is_prime(f)]
    print("Valid door codes:", *primes)
# QUESTION 2
def essay_format():
    n, k = map(int, input("Enter N and K: ").split())
    words = input("Enter words: ").split()
    line = ""
    for word in words:
        if len(line) + len(word) + (1 if line else 0) <= k:
            line += (" " if line else "") + word
        else:
            print(line)
            line = word
    print(line)
# QUESTION 3
def banana_borrow():
    k, n, w = map(int, input("Enter k n w: ").split())
    total = k * w * (w + 1) // 2
    borrow = total - n
    print("Amount to borrow:", max(0, borrow))
# QUESTION 4
def friends_problem():
    n = int(input("Enter number of problems: "))
    count = 0
    for _ in range(n):
        p, v, t = map(int, input().split())
        if p + v + t >= 2:
            count += 1
    print("Number of problems solved:", count)

# QUESTION 5
def distinct_values():
    n = int(input("Enter number of integers: "))
    nums = list(map(int, input().split()))
    print("Distinct count:", len(set(nums)))


