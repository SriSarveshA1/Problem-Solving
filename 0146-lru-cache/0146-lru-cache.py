class Node:
    def __init__(self,key,value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node(0,0)
        self.tail = Node(0,0)

        self.head.next = self.tail
        self.tail.prev = self.head 

        self.capacity = capacity
        self.map = {}
        
    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        
        # Remove it from the current position, and insert it to the front
        self.remove_it_any_position(self.map[key])
        self.insert_at_beginning(self.map[key])
        return self.map[key].value
            

    def remove_it_any_position(self,cur_node)->None:
        cur_node.prev.next = cur_node.next
        cur_node.next.prev = cur_node.prev
       
        
    def insert_at_beginning(self,cur_node)->None:
        cur_node.next = self.head.next
        self.head.next.prev = cur_node
        self.head.next = cur_node
        cur_node.prev = self.head
       

    def put(self, key: int, value: int) -> None:

        cur_node = None

        if len(self.map) < self.capacity:
            if key in self.map:
                cur_node = self.map[key]
                #Remove it from curpoistion and insert it at front
                self.remove_it_any_position(cur_node)
                self.insert_at_beginning(cur_node)
            else:
                # just insert it at front
                self.map[key] = Node(key,value)
                cur_node =  self.map[key]
                self.insert_at_beginning(cur_node)
        else:
            if key in self.map:
                cur_node = self.map[key]
                self.remove_it_any_position(cur_node)
                self.insert_at_beginning(cur_node)
            else:
                # Remove tail.prev node
                del self.map[self.tail.prev.key]
                self.remove_it_any_position(self.tail.prev)
                self.map[key] = Node(key,value)
                cur_node =  self.map[key]
                self.insert_at_beginning(cur_node)
        
        cur_node.value = value



# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)