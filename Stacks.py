#stack creation using list


# def create_stack():
#     stack=list()
#     return stack
# def isempty(stack):
#     return len(stack)==0
# def push(stack):
#     n=int(input('Enter the value to be inserted'))
#     stack.append(n)
#     print("\nPushed")
# def pop(stack):
#     if isempty(stack):
#         print("\nEmpty stack")
#         return
#     val=stack.pop()
#     print("\n poped value is", val)
# def display(stack):
#     print("\nThe stack elements are:")
#     for i in stack:
#         print(i)
# s1=create_stack()
# push(s1)
# push(s1)
# push(s1)
# push(s1)
# display(s1)
# pop(s1)
# pop(s1)


#stacks using collections.deque

# from collections import deque

# def create_stack():
#     stack=deque()
#     return stack
# def push(stack):
#     n=int(input('enter'))
#     stack.append(n)
# def pop(stack):
#     if stack:
#         val=stack.pop()
#         print("\n poped value is", val)
#     else:
#         print("\n The stack is empty")
# def display(stack):
#     if stack:
#         print("\nThe Stack Elements are:")
#         for i in stack:
#             print(i)
#     else:
#         print("\nThe stack is empty")
# s2=create_stack()
# push(s2)
# push(s2)
# push(s2)
# push(s2)
# push(s2)
# push(s2)
# display(s2)
# pop(s2)
# pop(s2)
# pop(s2)

#stack using queue.LifoQueue
# A LIFO queue is nothing but a stack. Hence, we can easily and effectively implement a stack in Python using the queue module. 
#For a LifoQueue, we have certain functions that are useful in stack implementation, 
#such as qsize(), full(), empty(), put(n), get()
 
from queue import LifoQueue
def create_stack():
    stack=LifoQueue(maxsize=8)
    return stack
def push(stack):
    item=int(input('Enter the Item:'))
    if(stack.full()):
        print("\nThe stack is full")
    else:
        stack.put(item)
        print("\nThe stack size is " , stack.qsize())
def pop(stack):
    if(stack.empty()):
        print("\nThe stack is empty")
    else:
        val=stack.get()
        print("\nThe deleted item is " , val)
        print("\nThe stack size is ",stack.qsize())
#as lifoqueue is not iterable.
def display(stack):
    if stack.empty():
        print("\nThe stack is empty")
    else:
        items = []
        while not stack.empty():
            item = stack.get()
            items.append(item)
        for i in items:
            print(i)
        # Restore items back to the stack
        for item in reversed(items):
            stack.put(item)
s3=create_stack()
push(s3)
push(s3)
push(s3)
push(s3)
push(s3)
display(s3)
pop(s3)
pop(s3)
