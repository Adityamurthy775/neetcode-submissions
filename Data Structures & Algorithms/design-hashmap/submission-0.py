class MyHashMap:

    def __init__(self):
        self.val={}
        

    def put(self, key: int, value: int) -> None:
        if key in self.val.keys():
            self.val[key]=value
        else:
            self.val[key]=value

    def get(self, key: int) -> int:
        if key in self.val.keys():
            return self.val[key]
        return -1
    def remove(self, key: int) -> None:
        if key in self.val.keys():
            self.val.pop(key)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)