
class MinStack:
    def __init__(self):
        self.items = []  # (value, smallest so far)

    def push(self, val):
        if not self.items:
            self.items.append((val, val))
        else:
            current_min = min(val, self.items[-1][1])
            self.items.append((val, current_min))

    def pop(self):
        if self.items:
            self.items.pop()

    def top(self):
        if self.items:
            return self.items[-1][0]
        return None

    def getMin(self):
        if self.items:
            return self.items[-1][1]
        return None


s = MinStack()
s.push(-2)
s.push(0)
s.push(-3)
print(s.getMin())
s.pop()
print(s.top())
print(s.getMin())

