#LINKED LIST CREATION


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


#Insertion and deletion  in Linked List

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
                print(n.val,"--->",end='')
                n=n.next
    def add_beg(self):
        n=int(input("\nEnter the value to be inserted: "))
        newnode=Node(n)
        newnode.next=self.head
        self.head=newnode
    def end_beg(self):
        n=int(input('\nEnter the value to be inserted:'))
        newnode=Node(n)
        if self.head is None:
            self.head=newnode
        else:
            n=self.head
            while n.next is not None:
                n=n.next
            n.next=newnode
    def specific_pos(self):
        n = int(input('\nEnter the value to be inserted:'))
        pos = int(input('\nEnter the position:'))
        newnode = Node(n)
        if pos == 0:
            newnode.next = self.head
            self.head = newnode
        else:
            current = self.head
            for i in range(pos - 1):  # Loop pos - 1 times to get to the node just before the desired position
                if current is None:
                    print("Position out of range")
                    return
                current = current.next
            if current is None:
                print("Position out of range")
                return
            newnode.next = current.next
            current.next = newnode
    def del_beg(self):
        if self.head is None:
            print("Linked List is Empty is not possible to delete")
        else:
            self.head=self.head.next
    def del_end(self):
        if self.head is None:
            print("Linked List is Empty is not possible to delete")
        else:
            n=self.head
            while n.next.next is not None:
                n=n.next
            n.next=None
    def specific_del(self):
        if self.head is None:
            print("Linked List is Empty, deletion is not possible")
        else:
            position = int(input('Enter the Position to delete: '))
            if position == 0:
                self.head = self.head.next
            else:
                current = self.head
                for i in range(position):
                    if current.next is None:
                        print("Position is out of range")
                        return
                    current = current.next
                if current.next is None:
                    print("Position is out of range")
                    return
                current.next = current.next.next



n1=Node(10)
n2=Node(20)
n3=Node(30)
l1=linkedlist()
l1.head=n1
n1.next=n2
n2.next=n3

# l1.print_LL()

l1.add_beg()
# l1.print_LL()

l1.end_beg()
# l1.print_LL()

l1.specific_pos()
# l1.print_LL()

l1.del_beg()
# l1.print_LL()

l1.del_end()
# print(l1.print_LL())
print(l1.print_LL())
l1.specific_del()
print('\n')
print(l1.print_LL())