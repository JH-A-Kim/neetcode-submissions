
class LRUCache:
    # What data structure should this use? Theoretically after a get operation the key value pair moves to the front as it was the most recently used. a put should add or if adding the value would increase the size beyond what its built for then we remove the least recently used value. Theoretically a queue wouldnt work because we need to find an individual value can use a hash map to get and remove the value. But then can use a linked list to get the ordering. and we maintain the pointer to the values inside that value. in the hash map so we can access it. Using a doubly linked list. 

    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.cap = capacity
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key) # where the end is the most recently used.
        return self.cache[key]
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value

        if len(self.cache)>self.cap:
            self.cache.popitem(last = False)
        
