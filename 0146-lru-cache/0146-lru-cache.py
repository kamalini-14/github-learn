class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.d={}
        self.l=[]
    def get(self, key: int) -> int:
        if key not in self.d:
            return -1
        self.l.remove(key)
        self.l.insert(0,key)
        return self.d[key]
    def put(self, key: int, value: int) -> None:
        if key in self.d:
            self.d[key]=value
            self.l.remove(key)
            self.l.insert(0,key)
            return 
        if len(self.d)==self.capacity:
            a=self.l.pop()
            del self.d[a]
        self.d[key]=value
        self.l.insert(0,key)
        

# Your LRUCachreture object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)