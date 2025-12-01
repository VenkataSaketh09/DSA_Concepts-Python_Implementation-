class Node:
    def __init__(self, value):
        self.val=value
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def print_LL(self):
        if self.head is None:
            print("Linked List is Empty")
        else:
            n=self.head
            while n is not None:
                print(n.val)
                n=n.next
n1=Node(10)
n2=Node(20)
n3=Node(30)
LL1=linkedlist()
LL1.print_LL()  #o/p:linked list is empty
LL1.head=n1
n1.next=n2
n2.next=n3
LL1.print_LL() 