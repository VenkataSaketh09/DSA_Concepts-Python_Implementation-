#creating queue using list

# def create_queue():
#     qu=[]
#     return qu
# def Enqueue(qu):
#     n=int(input('Enter the value to be inserted'))
#     qu.append(n)
#     print("\nInserted")
# def Dequeue(qu):
#     if len(qu)==0:
#         print("\nEmpty queue")
#     else:
#         print('\n',qu[0],"--->",end='')
#         qu.pop(0)
# def display(qu):
#     if len(qu)==0:
#         print("\nThe queue is empty")
#     else:
#         print("\nThe queue elements are:")
#         for i in qu:
#             print(i)
# q1=create_queue()
# Enqueue(q1)
# Enqueue(q1)
# Enqueue(q1)
# display(q1)
# Dequeue(q1)
# Dequeue(q1)
# display(q1)


#creating queue using queue module


# from queue import Queue
# def create_queue():
#     qu=Queue(maxsize=7)
#     return qu
# def enqueue(qu):
#     n=int(input('Enter the value to be inserted'))
#     qu.put(n)
#     print("\nInserted")
# def dequeue(qu):
#     if qu.empty():
#         print("\nEmpty queue")
#     else:
#         print('\n',qu.get(),"--->",end='')
#         print("the size of queue is:",qu.qsize())
# def display(qu):
#     items = list(qu.queue)
#     if not items:
#         print("\nThe queue is empty")
#     else:
#         for item in items:
#             print(item)

# q2=create_queue()
# enqueue(q2)
# enqueue(q2)
# enqueue(q2)
# display(q2)
# dequeue(q2)
# dequeue(q2)
# display(q2)


from collections import deque

qu1=deque(maxlen=20)
qu2=deque((1,2,3,4,5))
qu3=deque([1,2,3,4,5])
qu4=deque(range(1,5))
qu5=deque("abcd")
di1={'one':1,'two':2,'three':3,'four':4}
qu6=deque(di1.keys())
qu7=deque(di1.values())
qu8=deque(di1.items())

print(qu2.popleft())
print(qu2.popleft())
print(qu3.pop())
print(qu3.pop())

qu4.append(10)
qu4.append(20)
qu5.appendleft('e')
qu5.appendleft('f')

print(qu4)
print(qu5)

for i in qu4:
    print(i)
