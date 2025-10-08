from node import Node 

class SinglyLinkedList:
    def __init__(self):
       
        self.head = None

    def is_empty(self):
        return self.head is None

    def append(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def insert(self, index, data):
    
        if index < 0:
            raise IndexError("Index cannot be negative")
        new_node = Node(data)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        current_index = 0
        while current and current_index < index - 1:
            current = current.next
            current_index += 1
        if current is None:
            raise IndexError("Index out of bounds")
        new_node.next = current.next
        current.next = new_node

    def pop(self, index=None):
       
        if self.is_empty():
            raise IndexError("Pop from empty list")
        if index is None:
            if self.head.next is None:
                data = self.head.data
                self.head = None
                return data
            current = self.head
            while current.next and current.next.next:
                current = current.next
            data = current.next.data
            current.next = None
            return data
        else:
            if index < 0:
                raise IndexError("Index cannot be negative")
            if index == 0:
                data = self.head.data
                self.head = self.head.next
                return data
            current = self.head
            current_index = 0
            while current.next and current_index < index - 1:
                current = current.next
                current_index += 1
            if current.next is None:
                raise IndexError("Index out of bounds")
            data = current.next.data
            current.next = current.next.next
            return data

    def remove_at_index(self, index):
        return self.pop(index)

    def search(self, data):
       
        current = self.head
        index = 0
        while current:
            if current.data == data:
                return index
            current = current.next
            index += 1
        return -1

    def display(self):
        current = self.head
        result = ""
        while current:
            result += str(current.data) + " -> "
            current = current.next
        result += "None"
        print(result)


if __name__ == "__main__":
    linked_list = SinglyLinkedList()

    linked_list.append(10)
    linked_list.append(20)
    linked_list.append(30)
    linked_list.display()  
    linked_list.insert(1, 15)
    linked_list.display() 
    popped = linked_list.pop()
    print("Popped:", popped) 
    linked_list.display()  

    popped_head = linked_list.pop(0)
    print("Popped head:", popped_head)  
    linked_list.display()  

    pos = linked_list.search(20)
    print("Found at index:", pos)  

    linked_list.remove_at_index(0)
