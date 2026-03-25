li=[2,3,4,5,4]
y=[1,"hi",3.7,True]
print(li)
print(y)
stack=[]
stack.append('A')
stack.append('B')
stack.append('C')
print("stack:",stack)
top =stack[-1]
print("topelement",top)
element=stack.pop()
print("popped element:",element)
isEmpty =not bool(stack)
print("is Empty:",isEmpty)
print("size:",len(stack))

class Stack:
    def __init__(self):
        self.stack=[]

    def push(self,element):
        self.stack.append(element)

    def pop(self):
        if self.isEmpty():
            return"stack is empty"
        return self.stack.pop()

    def peek(self):
        if self.isEmpty():
            return "stack is empty"
        return self.stack[-1]   
    def isEmpty(self):
        return len(self.stack)==0
    def size(self):
        return len(self.stack)
myStack=Stack()   
myStack.push('A')
myStack.push('B')
myStack.push('C')
myStack.push('D')
print("Stack:",myStack.stack)
print("Pop",myStack.pop())
print("stack after pop",myStack.stack)
print("peek",myStack.peek())
print("isEmpty",myStack.isEmpty())
print("size:",myStack.size())