class LRUCache:
    def __init__(self, capacity: int):
        self.LR = OrderedDict()
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key in self.LR:
            self.LR.move_to_end(key)
            return self.LR[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.LR:
            self.LR[key] = value
            self.LR.move_to_end(key)
        else:
            if len(self.LR) >= self.capacity:
                self.LR.popitem(last=False)
            self.LR[key] = value