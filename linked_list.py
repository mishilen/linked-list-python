class Node:
    def __init__(self, value):
        self.current = value
        self.tail = None

    @property
    def head(self):
        return self.current
        
    @property
    def next(self):
        return self.tail

    def __str__(self):
        return f"{self.current}"

class LinkedList:
    def __init__(self):
        self.head = None

    # adding to the linked list
    def append(self, value) -> None:
        new_node = Node(value)

        if self.head == None:
            self.head = new_node
            return

        current = self.head
            
        while current.next != None:
            current = current.next
        
        current.tail = new_node

    def traverse(self) -> None:
        current = self.head
            
        while current != None:
            print(f"{current}", end=" ")
            current = current.next

        print()

    def search(self, value) -> bool:
        current = self.head
            
        while current != None:
            if value == current.head:
                return True
                
            current = current.next

        return False

    def remove(self, value) -> bool:
        current = self.head

        if current == None:
            return False
            
        if current.head == value:
            self.head = current.next
            del current
            return True

        while current.next != None:
            next_val = current.next

            if next_val.head == value:
                current.tail = next_val.next
                del next_val
                return True
            
            current = current.next

        return False


if __name__ == "__main__":
    l_list = LinkedList()
    print(l_list.head)
    l_list.append(10)
    print(l_list.head.head, l_list.head.tail)
    l_list.append(20)
    print(l_list.head.head, l_list.head.tail.head)
    l_list.append(30)
    print(l_list.head.tail.head, l_list.head.tail.tail.head)
    l_list.append(40)
    print(l_list.head.tail.tail.head, l_list.head.tail.tail.head)