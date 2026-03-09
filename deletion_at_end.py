class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def traverse(head):
    currentnode=head
    while currentnode:
        print(currentnode.data,end="->")
        currentnode=currentnode.next
    print("null")

def delete_at_end(head):
    if head is None:
        return head
    if head.next is None:
        return None
    p=head
    while p.next.next is not None:
        p=p.next
    p.next=None
    return head
node1=Node(10)
node2=Node(20)
node3=Node(30)
node1.next=node2
node2.next=node3
print(traverse(node1))
node1=delete_at_end(node1)
traverse(node1)
    