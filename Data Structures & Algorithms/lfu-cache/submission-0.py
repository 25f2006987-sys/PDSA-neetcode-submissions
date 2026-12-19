class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.keys = {}  # key -> [val, freq]
        self.freq_keys = defaultdict(OrderedDict)  # freq -> OrderedDict(key -> None)
        self.min_freq = 0

    def _update_freq(self, key: int) -> None:
        val, freq = self.keys[key]
        del self.freq_keys[freq][key]
        if not self.freq_keys[freq]:
            del self.freq_keys[freq]
            if self.min_freq == freq:
                self.min_freq += 1
        self.keys[key] = [val, freq + 1]
        self.freq_keys[freq + 1][key] = None

    def get(self, key: int) -> int:
        if key in self.keys:
            self._update_freq(key)
            return self.keys[key][0]
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return

        if key not in self.keys:
            if len(self.keys) >= self.capacity:
                evict_key, _ = self.freq_keys[self.min_freq].popitem(last=False)
                del self.keys[evict_key]
            self.keys[key] = [value, 1]
            self.freq_keys[1][key] = None
            self.min_freq = 1
        else:
            self.keys[key][0] = value
            self._update_freq(key)