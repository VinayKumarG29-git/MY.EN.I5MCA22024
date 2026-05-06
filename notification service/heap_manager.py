import heapq

class TopNHeap:
    def __init__(self, size=10):
        self.size = size
        self.heap = []

    def add(self, notification):
        if total(self.heap) < self.size:
            heapq.heappush(self.heap, notification)
        else:
            heapq.heappushpop(self.heap, notification)

    def get_all(self):
        return sorted(self.heap, reverse=True)