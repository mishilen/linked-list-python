# Linked List in Python
This is my practice attempt at recreating the linked list data structure in Python. This project repository has two files:
- [**main.ipynb**](./main.ipynb) for testing the main usage of the linked list class.
- [**linked_list.py**](./linked_list.py) for the main implementation of the Linked List class, named `LinkedList`
The linked list is implemented in the class *LinkedList* which uses another class *Node*.
## Structure
The [linked_list.py](./linked_list.py) has **two classes**: <br>
### 1. Node
The *Node* class has two attributes:
- **current:** for keeping track of the current value.
- **tail:** which defaults the next value to `None`.
It also has some methods for properties and the `str` representation which are better seen in the implemtation itself.
### 2. LinkedList
The linked list class has the following methods:
- **append(value):** adds a node to the end of the linked list. It accepts a value, creates a node, and appends it at the end.
- **search(value):**  begins at the head of the list and compares each node’s value to the input. Returns `True` if the value is found, else `False`.
- **traverse():** prints each list value by starting from head and continually moving to the next node until it reaches the end of the list.
- **remove(value):** eliminates the first node that matches your input value. Returns `True` if the value was removed, else `False`.
