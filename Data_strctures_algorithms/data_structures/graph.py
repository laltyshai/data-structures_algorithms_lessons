class Node:
    def __init__(self,val=None, next=None):
        self.val=val
        self.next=next
class Graph:
    def __init__(self):
        self.arr={}
    def add_vertex(self, value):
        if value not in self.arr:
            self.arr[value]=[]
    def add_vertex(s, start,end, directed):
        s.add_vertex(start)
        s.add_vertex(end)
        s.arr[start].append(end)
        if not directed:
            s.arr[end].append(start)
def display(self):
        for vertex, neighbors in self.arr.items():
            print(f"{vertex} -> {neighbors}")

def breadth_first(self):
    pass
def deept_first(self):
    pass