class Node:
    def __init__(self,data):
        self.data=data
        self.next=None      
      
def traverse(head, laps=2):
    if not head:
        return
    
    currentnode=head
    total_steps=3*laps
    count=0
    while count < total_steps:
        print(currentnode.data,end="->")

        currentnode = currentnode.next
        count +=1
            
    print("loop........")

node1=Node(10)
node2=Node(20)
node3=Node(30)
node1.next=node2
node2.next=node3
node3.next=node1
traverse(node1)