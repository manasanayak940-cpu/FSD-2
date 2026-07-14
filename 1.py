class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class sll:
    def __init__(self):
        self.head=None
    def insert(self,data):
        newnode=node(data)
        newnode.next=self.head
        self.head=newnode
    def display(self):
        current=self.head
        while current:
            print(current.data)
            current=current.next
    def remove(self):
        self.head=self.head.next
    def search(self,key):
        current=self.head
        while current:
            if current.data==key:
                return True
            current=current.next
        return False
l=sll()
l.insert(10)
l.insert(20)
l.insert(30)
l.display()
print(l.search(10))
print("remove")
l.remove()
l.display()
