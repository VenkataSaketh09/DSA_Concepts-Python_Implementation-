class Node:
    def __init__(self,value):
        self.val=value
        self.prev=None
        self.next=None
class DoublyLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
    def add_node(self,value):
        newnode=Node(value)

        if(self.head is None):
            self.head=self.tail=newnode
            self.head.prev=None
            self.tail.next=None
        else:
            self.tail.next=newnode
            newnode.prev=self.tail
            self.tail=newnode
            self.tail.next=None
    def insert_beg(self):
        n=int(input("\nEnter the value to be inserted: "))
        newnode=Node(n)
        newnode.next=self.head
        newnode.prev=None
        if self.head is None:
            self.head=self.tail=newnode
            self.head.prev=None
            self.tail.next=None
        else:
            self.head.prev=newnode
            newnode.next=self.head
            self.head=newnode
            self.head.prev=None
    def insert_end(self):
        n=int(input("\nEnter the value to be inserted:"))
        newnode=Node(n)
        newnode.next=newnode.prev=None
        if self.head is None:
            self.head=self.tail=newnode
            self.head.prev=None
            self.tail.next=None
        else:
            self.tail.next=newnode
            newnode.prev=self.tail
            newnode.next=None
            self.tail=newnode
    def specific_pos(self):
            n=int(input("\nEnter the value to be inserted:"))
            pos=int(input("\nEnter the Position to be inserted:"))
            newnode=Node(n)
            newnode.next=newnode.prev=None
            if self.head is None:
                self.head=self.tail=newnode
                self.head.prev=None
                self.tail.next=None
            else:
                current=self.head
                for i in range(pos-2):
                    if current is None:
                        print("position out of range")
                        return
                    current=current.next
                if current is None:
                    print("position out of range")
                    return
                newnode.prev=current
                newnode.next=current.next
                current.next=newnode
    def del_beg(self):
        if self.head is None:
            print("Unable to delete")
            return
        self.head=self.head.next
        self.head.prev=None
        print("\nDeleted Successfully")
    def del_end(self):
        if self.head is None:
            print("Unable to delete")
            return
        temp=self.tail.prev
        temp.next=None
        self.tail.prev=None
        self.tail=None
        print("\nDeleted Successfully")
    def specific_del(self):
        posi = int(input("\nEnter the position to be deleted: "))
        current = self.head
        if current is None:
            print("List is empty")
            return
        for i in range(posi-1):
            if current is None:
                print("Position out of range")
                return
            current = current.next

    
        if current is None:
            print("Position out of range")
            return
        if current == self.head:
            self.head = current.next

        if current.prev is not None:
            current.prev.next = current.next
        if current.next is not None:
            current.next.prev = current.prev
        current.data = None
        print("\nDeleted Successfully")

    def display(self):
        if self.head is None:
            print("Doubly linked list is empty")
        else:
            n=self.head
            while n  is not None:
                print(n.val)
                n=n.next
    
dl1=DoublyLinkedList()
dl1.add_node(10)
dl1.add_node(20)
dl1.add_node(30)
dl1.display()
# print(dl1.tail.val)
dl1.insert_beg()
dl1.display()
dl1.insert_end()
dl1.display()
dl1.specific_pos()
dl1.display()
dl1.del_beg()
dl1.display()
dl1.del_end()
dl1.display()
dl1.specific_del()
dl1.display()