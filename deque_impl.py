#!/usr/bin/env python3
"""Double-ended queue from scratch."""
class Deque:
    def __init__(self):self.data=[]
    def push_back(self,v):self.data.append(v)
    def push_front(self,v):self.data.insert(0,v)
    def pop_back(self):return self.data.pop()
    def pop_front(self):return self.data.pop(0)
    def __len__(self):return len(self.data)
