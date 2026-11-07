class PriorityQueue:
    def __init__(self):
        self._data = []
        self._counter = 0

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def push(self, item, priority):
        self._data.append((priority, self._counter, item))
        self._counter += 1

    def _find_min_index(self):
        best = 0
        for i in range(1, len(self._data)):
            current = self._data[i]
            best_pair = self._data[best]
            if current[0] < best_pair[0] or (current[0] == best_pair[0] and current[1] < best_pair[1]):
                best = i
        return best

    def pop(self):
        if not self._data:
            raise IndexError
        index = self._find_min_index()
        return self._data.pop(index)[2]

    def peek(self):
        if not self._data:
            raise IndexError
        index = self._find_min_index()
        return self._data[index][2]