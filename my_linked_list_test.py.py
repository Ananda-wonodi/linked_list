# Node class
class Node:
    def __init__(self, data):
     self.data = data
     self.next = None

#Linked List class
class LinkedList:
    def __init__(self):
     self.head = None

    def append (self, data):
        new_node = Node(data)
        if self.head is None:
          self.head = new_node
          return 
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def display(self):
       current=self.head
       while current:
         print (current.data, end= "")
         current = current.next
       print ("None")

 #Testing the linked list
my_list = LinkedList
my_list.append (10) # number  
my_list.append(20)  # number
my_list.append(30)  # number
        
my_list.display()


        

          



